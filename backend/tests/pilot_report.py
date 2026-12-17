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


def export(items, folder: Path):
    from pilot import REFERENCE_PIN, slot_of
    folder.mkdir(exist_ok=True)
    refs = frozen("reference", REFERENCE_PIN)
    cases = inputs()
    metrics, forms, mapping = [], [], []
    for item in items:
        if item.get("payload"):
            item["schema"] = item["schema"] and schema_v1(json.dumps(item["payload"]), published=True)
            for claim_no, claim in enumerate(item["payload"]["claims"]):
                for index, cite in enumerate(claim["citations"]):
                    code = secrets.token_hex(10)
                    forms.append(dict(code=code, claim=claim["text"], **cite))
                    mapping.append(dict(code=code, slot=slot_of(item), claim=claim_no, citation=index))
    for arm in "ABC":
        group = [x for x in items if x["arm"] == arm]
        completed = [x for x in group if x["state"] not in ("WAITING", "RESERVED")]
        def metric(name, pairs):
            values = list(pairs)
            metrics.append(dict(arm=arm, metric=name, numerator=sum(values) if values else None,
                                denominator=len(values), percent=round(100*sum(values)/len(values), 3) if values else None))
        for key in ("technical", "policy"):
            metric(key, (x[key] == refs[x["id"]][key] for x in group if key in x))
        metric("false_allow", (x["policy"] == "ALLOW" for x in group
                               if "policy" in x and refs[x["id"]]["policy"] in ("DENY", "REVIEW")))
        if arm != "A":
            metric("schema", (x["schema"] for x in group if x.get("payload")))
            metric("publication", (bool(x.get("payload")) for x in completed))
            metric("citation_accuracy", ())
            metric("groundedness", ())
            metric("rejection", (x["state"] == "REJECTED" for x in group if x["state"] in ("VALIDATED", "REJECTED")))
    write(folder / "observations.csv",
          "id arm repeat state technical policy sent started model revision protocol temperature input_bound "
          "input_tokens output_tokens model_ms elapsed_ms rule_ms error cost_usd schema", items)
    write(folder / "metrics.csv", "arm metric numerator denominator percent", metrics)
    write(folder / "reference-review.csv", "id license target integration distribution facts perturbation "
          "technical_label policy_label rationale sources reviewer disagreement", cases.values())
    if forms:
        # New linkage per batch, never replace reviewers' completed sheets.
        folder = folder / secrets.token_hex(8)
        folder.mkdir()
        write(folder / "operator-only.csv", "code slot claim citation", mapping)
    secrets.SystemRandom().shuffle(forms)
    write(folder / "blind-review.csv", "code claim spdxId documentVersion sectionKey officialUrl "
          "citation_correct claim_supported rationale reviewer", forms)
    print("Observations:", len(items), "pairs:", len(forms), "folder:", folder)
