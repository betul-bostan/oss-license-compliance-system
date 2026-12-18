"""Offline export. Only the operator sees the linkage file."""
import csv
import json
from pathlib import Path
import secrets

from pilot_arms import frozen, inputs
from test_ai_audit import schema_v1


def write(path, columns, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        out = csv.DictWriter(stream, fieldnames=columns.split(), extrasaction="ignore", lineterminator="\n")
        out.writeheader()
        for row in rows:
            out.writerow({k: "'" + v if isinstance(v, str) and v.lstrip().startswith(("=", "+", "-", "@"))
                          else v for k, v in row.items()})


# Independent metadata screen. Presence here does not establish entailment.
DOCUMENTS = {
    "GPL-2.0-only": ("2.0", "https://opensource.org/license/gpl-2.0"),
    "GPL-3.0-only": ("3.0", "https://opensource.org/license/gpl-3.0"),
    "MIT": ("unversioned-v3.29.0", "https://opensource.org/license/mit"),
    "Apache-2.0": ("2.0", "https://www.apache.org/licenses/LICENSE-2.0"),
    "Linux-syscall-note": ("unversioned-v3.29.0", "https://spdx.org/licenses/Linux-syscall-note.html"),
}
MISSING_GRANT = {"GPL-2.0-only": {"9"}, "GPL-3.0-only": {"14"}}
SOURCE_ONLY = {"MIT": {"permission-notice"}, "GPL-3.0-only": {"4", "5"}}
SCOPE = {
    "EV09-01": MISSING_GRANT,
    "EV09-02": {"Apache-2.0": {"3", "9"}, "GPL-2.0-only": {"6", "7"}},
    "EV09-03": {"Apache-2.0": {"3", "4", "4d"}, "GPL-3.0-only": {"4", "5", "6", "11"}},
    "EV09-04": SOURCE_ONLY,
    "EV09-05": {"Linux-syscall-note": {"note"}},
    "EV09-06": SOURCE_ONLY,
    "EV09-07": MISSING_GRANT,
}


def in_scope(case, cite):
    license_id = cite["spdxId"]
    return (DOCUMENTS.get(license_id) == (cite["documentVersion"], cite["officialUrl"])
            and cite["sectionKey"] in SCOPE[case].get(license_id, ()))


def export(items, folder: Path):
    from pilot import REFERENCE_PIN, slot_of, validation_detail
    folder.mkdir(exist_ok=True)
    refs = frozen("reference", REFERENCE_PIN)
    cases = inputs()
    metrics, forms, mapping = [], [], []
    for item in items:
        item["validation_detail"] = validation_detail(item)
        if item["protocol"] == "exploratory-v2":
            item.setdefault("timeout_seconds", 20)
        if item.get("payload"):
            item["schema"] = item["schema"] and schema_v1(json.dumps(item["payload"]), published=True)
            for claim_no, claim in enumerate(item["payload"]["claims"]):
                for index, cite in enumerate(claim["citations"]):
                    code = secrets.token_hex(10)
                    forms.append(dict(code=code, claim=claim["text"], **cite))
                    mapping.append(dict(code=code, protocol=item["protocol"], slot=slot_of(item), claim=claim_no, citation=index))
    for protocol, arm in sorted({(x["protocol"], x["arm"]) for x in items}):
        group = [x for x in items if x["arm"] == arm and x["protocol"] == protocol
                 and x["state"] not in ("WAITING", "RESERVED")]
        def metric(name, pairs):
            values = list(pairs)
            metrics.append(dict(protocol=protocol, arm=arm, metric=name, numerator=sum(values) if values else None,
                                denominator=len(values), percent=round(100*sum(values)/len(values), 3) if values else None))
        for key in ("technical", "policy"):
            metric(key, (x[key] == refs[x["id"]][key] for x in group if key in x))
        metric("false_allow", (x["policy"] == "ALLOW" for x in group
                               if "policy" in x and refs[x["id"]]["policy"] in ("DENY", "REVIEW")))
        if arm != "A":
            metric("schema", (x["schema"] for x in group if x.get("payload")))
            metric("publication", (bool(x.get("payload")) for x in group))
            metric("candidate_schema", (x["candidate_schema"] for x in group if "candidate_schema" in x))
            pairs, claim_sources = [], {}
            for x in group:
                for claim in x.get("payload", {}).get("claims", []):
                    hits = [in_scope(x["id"], c) for c in claim["citations"]]
                    pairs.extend(hits)
                    key = (slot_of(x), claim["text"].strip())
                    claim_sources[key] = claim_sources.get(key, False) or any(hits)
            metric("citation_in_scope", pairs)
            metric("claim_with_scoped_citation", claim_sources.values())
            metric("citation_accuracy", ())
            metric("groundedness", ())
            metric("abstention", (x["state"] == "ABSTAINED" for x in group
                                  if x["state"] in ("VALIDATED", "ABSTAINED", "REJECTED")))
            metric("rejection", (x["state"] == "REJECTED" for x in group if x["state"] in ("VALIDATED", "REJECTED")))
    # Model text is private local evidence, not a validated publication.
    with (folder / "model-candidates.jsonl").open("w", encoding="utf-8") as stream:
        for item in items:
            if "model_candidate" in item:
                print(json.dumps({"protocol": item["protocol"], "slot": slot_of(item), "candidate": item["model_candidate"]},
                                 ensure_ascii=False), file=stream)
    write(folder / "observations.csv",
          "id arm repeat state technical policy sent started model revision protocol temperature input_bound "
          "input_tokens output_tokens model_ms elapsed_ms rule_ms error cost_usd candidate_schema schema mode quota_basis finish_reason validation_detail original_state timeout_seconds closure_basis", items)
    columns = "protocol arm metric numerator denominator percent"
    write(folder / "metrics.csv", columns, metrics)
    for protocol in ("exploratory-v2", "exploratory-v3", "offline"):
        write(folder / f"metrics-{protocol}.csv", columns, [m for m in metrics if m["protocol"] == protocol])
    write(folder / "reference-review.csv", "id license target integration distribution facts perturbation "
          "technical_label policy_label rationale sources reviewer disagreement", cases.values())
    if forms:
        # New linkage per batch, never replace reviewers' completed sheets.
        folder = folder / secrets.token_hex(8)
        folder.mkdir()
        write(folder / "operator-only.csv", "code protocol slot claim citation", mapping)
    secrets.SystemRandom().shuffle(forms)
    write(folder / "blind-review.csv", "code claim spdxId documentVersion sectionKey officialUrl "
          "citation_correct claim_supported rationale reviewer", forms)
    print("Observations:", len(items), "pairs:", len(forms), "folder:", folder)
