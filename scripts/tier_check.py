#!/usr/bin/env python3
"""Lightweight checks for the available model pool and dispatch choices.

    python scripts/tier_check.py --agent NAME [--project DIR] [--pool FILE]
                                 [--provider-sep CHAR] [--json]

Does not read tier-models.json or require project/global model selections. FILE is a
JSON list of model ids shown by the current agent. CHAR separates provider and model
in those ids; when provided, C5 reports dispatch candidates offered by multiple
providers so the user can choose a provider for that call. Exit 0 means no must-fix;
exit 1 means the supplied pool could not be checked.
"""
import argparse
import json
import os
import sys

MUST, REVIEW = "must-fix", "review"


def finding(code, severity, text):
    return {"code": code, "severity": severity, "text": text}


def run_checks(pool_path, provider_sep=None):
    findings = []
    report = {"pool": {"path": pool_path, "exists": False}, "findings": findings}
    if not pool_path:
        findings.append(finding("C4", REVIEW, "model pool not checked (pass --pool)"))
        return report

    report["pool"]["exists"] = os.path.isfile(pool_path)
    try:
        with open(pool_path, encoding="utf-8-sig") as f:
            pool = json.load(f)
        if not isinstance(pool, list) or not all(isinstance(p, str) and p.strip() for p in pool):
            raise ValueError("expected a list of non-empty model ids")
    except (OSError, ValueError) as e:
        findings.append(finding("C4", MUST, f"pool file could not be read ({e})"))
        return report

    if provider_sep:
        groups = {}
        for pid in pool:
            if provider_sep in pid:
                provider, model_part = pid.split(provider_sep, 1)
                groups.setdefault(model_part, set()).add(provider)
        for model_part, providers in sorted(groups.items()):
            if len(providers) > 1:
                findings.append(finding(
                    "C5", REVIEW,
                    f"model '{model_part}' is offered by {len(providers)} providers "
                    f"({', '.join(sorted(providers))}): choose the provider for this dispatch",
                ))
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--agent", required=True, help="agent whose model pool is being checked")
    ap.add_argument("--project", help="accepted for compatibility; no project model file is read")
    ap.add_argument("--pool")
    ap.add_argument("--provider-sep", dest="provider_sep")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    report = run_checks(a.pool, a.provider_sep)
    if a.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        for f in report["findings"]:
            print(f"[{f['severity']}] {f['code']}: {f['text']}")
        if not any(f["severity"] != "info" for f in report["findings"]):
            print("OK")
    return 1 if any(f["severity"] == MUST for f in report["findings"]) else 0


if __name__ == "__main__":
    sys.exit(main())
