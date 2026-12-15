"""Bounded recursive descent for the SPDX license expression profiles."""

from dataclasses import dataclass
import re
from typing import Any, Callable, Literal

from app.domain.spdx_catalog import LEGACY_ALIASES, PLANNED_KNOWLEDGE_IDS, load_catalog

Profile = Literal["SPDX-3.0.1", "SPDX-2.3.1"]
Node = dict[str, Any]
SPACE = " \t\r\n"
OPERATORS = {"AND", "OR", "WITH"}
WORD = re.compile(r"[A-Za-z0-9.-]+(?::[A-Za-z0-9.-]+)?")
REFERENCE = re.compile(
    r"(?:(?:DocumentRef-)([A-Za-z0-9.-]+):)?(LicenseRef|AdditionRef)-([A-Za-z0-9.-]+)"
)
REFERENCE_PREFIX = re.compile(r"(?:documentref|licenseref|additionref)-", re.IGNORECASE)
LATER_OPTIONS = {"GPL-2.0-or-later": "GPL-2.0-only"}


@dataclass(frozen=True, slots=True)
class SpdxLimits:
    max_length: int = 4096
    max_tokens: int = 256
    max_depth: int = 32

    def __post_init__(self) -> None:
        if not 1 <= self.max_length <= 64 * 1024:
            raise ValueError("SPDX length limit must be between 1 and 65536")
        if not 1 <= self.max_tokens <= 4096:
            raise ValueError("SPDX token limit must be between 1 and 4096")
        if not 1 <= self.max_depth <= 64:
            raise ValueError("SPDX parenthesis depth must be between 1 and 64")


class ExpressionError(ValueError):
    def __init__(self, code: str, position: int) -> None:
        super().__init__(code)
        self.code = code
        self.position = position


@dataclass(frozen=True, slots=True)
class Token:
    kind: str
    text: str
    start: int
    end: int


@dataclass(frozen=True, slots=True)
class ParsedExpression:
    root: Node
    expression: str
    issues: tuple[str, ...]
    legacy_aliases: tuple[tuple[str, str], ...]


def _tokens(text: str, limits: SpdxLimits, profile: Profile) -> list[Token]:
    tokens = []
    index = 0
    while index < len(text):
        start = index
        char = text[index]
        if char in SPACE:
            index += 1
            continue
        if len(tokens) >= limits.max_tokens:
            raise ExpressionError("TOKEN_LIMIT", start)
        if char in "()+":
            tokens.append(Token(char, char, start, start + 1))
            index += 1
            continue
        match = WORD.match(text, index)
        if match is None:
            raise ExpressionError("INVALID_CHARACTER", start)
        word = match.group()
        kind = word.upper()
        index = match.end()
        if kind in OPERATORS:
            if word != kind and (profile != "SPDX-3.0.1" or word != kind.lower()):
                raise ExpressionError("OPERATOR_CASE", start)
            delimiters = SPACE if kind == "WITH" else SPACE + "()"
            if (start > 0 and text[start - 1] not in delimiters) or (
                index < len(text) and text[index] not in delimiters
            ):
                raise ExpressionError("OPERATOR_SEPARATOR", start)
        else:
            kind = "ID"
        tokens.append(Token(kind, word, start, index))
    tokens.append(Token("EOF", "", len(text), len(text)))
    return tokens


class _Parser:
    def __init__(self, tokens: list[Token], profile: Profile, limits: SpdxLimits) -> None:
        self.tokens = tokens
        self.profile = profile
        self.limits = limits
        self.index = 0
        self.parts: list[str] = []
        self.issues: dict[str, None] = {}
        self.legacy_aliases: list[tuple[str, str]] = []
        self.catalog = load_catalog()

    @property
    def current(self) -> Token:
        return self.tokens[self.index]

    def _take(self, kind: str) -> Token:
        token = self.current
        if token.kind != kind:
            expected = {"ID": "IDENTIFIER", ")": "CLOSE_PAREN", "EOF": "END"}[kind]
            raise ExpressionError(f"EXPECTED_{expected}", token.start)
        self.index += 1
        return token

    def _chain(self, operator: str, parse_operand: Callable[[int], Node], depth: int) -> Node:
        first = parse_operand(depth)
        if self.current.kind != operator:
            return first
        children = [first]
        while self.current.kind == operator:
            self._take(operator)
            self.parts.append(f" {operator} ")
            children.append(parse_operand(depth))
        return {"kind": operator, "children": children}

    def _or(self, depth: int) -> Node:
        return self._chain("OR", self._and, depth)

    def _and(self, depth: int) -> Node:
        return self._chain("AND", self._term, depth)

    def _term(self, depth: int) -> Node:
        if self.current.kind == "(":
            if depth >= self.limits.max_depth:
                raise ExpressionError("PARENTHESIS_LIMIT", self.current.start)
            self._take("(")
            self.parts.append("(")
            node = self._or(depth + 1)
            self._take(")")
            self.parts.append(")")
            return node

        license_node = self._license()
        if self.current.kind != "WITH":
            return license_node
        self._take("WITH")
        self.parts.append(" WITH ")
        return {"kind": "WITH", "license": license_node, "addition": self._addition()}

    def _reference(self, token: Token, expected: str) -> Node | None:
        match = REFERENCE.fullmatch(token.text)
        if match is None:
            if REFERENCE_PREFIX.match(token.text) or ":" in token.text:
                raise ExpressionError("INVALID_REFERENCE", token.start)
            return None
        document, kind, name = match.groups()
        if kind != expected or (kind == "AdditionRef" and self.profile == "SPDX-2.3.1"):
            raise ExpressionError("INVALID_REFERENCE_OPERAND", token.start)
        issue = "ADDITION_REF_UNRESOLVED" if kind == "AdditionRef" else "LICENSE_REF_UNRESOLVED"
        self.issues[issue] = None
        self.parts.append(token.text)
        node: Node = {"kind": "ADDITION_REF" if kind == "AdditionRef" else "LICENSE_REF", "reference": name}
        if document is not None:
            node["document"] = document
        return node

    def _license(self) -> Node:
        token = self._take("ID")
        reference = self._reference(token, "LicenseRef")
        suffix = self.current.kind == "+"
        if suffix:
            if reference is not None or token.end != self.current.start:
                raise ExpressionError("INVALID_VERSION_SUFFIX", self.current.start)
            self._take("+")
        if reference is not None:
            return reference

        key = token.text.lower()
        if key in self.catalog.exceptions:
            raise ExpressionError("EXCEPTION_IN_LICENSE_POSITION", token.start)
        original = token.text + ("+" if suffix else "")
        mapped = LEGACY_ALIASES.get(original.lower())
        lookup = mapped.lower() if mapped else key
        entry = self.catalog.licenses.get(lookup)
        if entry is None:
            self.issues["UNKNOWN_LICENSE_ID"] = None
            identifier = token.text
        else:
            identifier = entry.identifier
            if entry.deprecated:
                self.issues["DEPRECATED_LICENSE_ID"] = None
            if LATER_OPTIONS.get(identifier, identifier) not in PLANNED_KNOWLEDGE_IDS:
                self.issues["OUTSIDE_KNOWLEDGE_SCOPE"] = None
        if mapped is not None:
            self.legacy_aliases.append((original, mapped))
            suffix = False
        self.parts.append(identifier + ("+" if suffix else ""))
        result: Node = {"kind": "LICENSE", "id": identifier}
        if suffix:
            result["orLater"] = True
        return result

    def _addition(self) -> Node:
        token = self._take("ID")
        reference = self._reference(token, "AdditionRef")
        if reference is not None:
            return reference
        key = token.text.lower()
        if key in self.catalog.licenses:
            raise ExpressionError("LICENSE_IN_EXCEPTION_POSITION", token.start)
        entry = self.catalog.exceptions.get(key)
        if entry is None:
            self.issues["UNKNOWN_EXCEPTION_ID"] = None
            identifier = token.text
        else:
            identifier = entry.identifier
            if entry.deprecated:
                self.issues["DEPRECATED_EXCEPTION_ID"] = None
        self.parts.append(identifier)
        return {"kind": "EXCEPTION", "id": identifier}

    def parse(self) -> ParsedExpression:
        root = self._or(0)
        self._take("EOF")
        return ParsedExpression(root, "".join(self.parts), tuple(self.issues), tuple(self.legacy_aliases))


def parse_expression(
    text: str, *, profile: Profile = "SPDX-3.0.1", limits: SpdxLimits = SpdxLimits(),
) -> ParsedExpression:
    if profile not in ("SPDX-3.0.1", "SPDX-2.3.1"):
        raise ValueError("Unknown SPDX expression profile")
    if len(text) > limits.max_length:
        raise ExpressionError("EXPRESSION_LENGTH_LIMIT", limits.max_length)
    return _Parser(_tokens(text, limits, profile), profile, limits).parse()
