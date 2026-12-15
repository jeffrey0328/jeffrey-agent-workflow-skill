#!/usr/bin/env python3
"""Pre-dispatch checks C1-C5 for the model tiers (references/tier-models.md § Pre-dispatch checks).

    python scripts/tier_check.py --agent NAME [--project DIR] [--global PATH]
                                 [--override-rel REL] [--pool FILE] [--provider-sep CHAR] [--json]

Reads only; never writes a tier value (every value is the user's pick). The global file is
`tier-models.json` in this skill's folder; the project override is `<DIR>/<REL>` (default
`.<NAME>/tier-models.json`); a missing override means the project follows the global file.
FILE is a JSON list of the model ids the current agent app shows in its pool (the agent writes
it from its own model lookup). CHAR is the separator the app's pool ids put between provider
and model (from the app's spec); with it, C5 reports every dispatched model that several
providers offer, so the main chat asks the user which provider to use before every dispatch.
Exit 0: no must-fix; exit 1: at least one must-fix.
"""
import argparse
import json
import os
import re
import sys

KEYS = ("advanced", "pure", "design", "fallback")
RUNS = ("agent", "cli")
CLIS = ("agent", "claude", "codex")
COMMENTISH = re.compile(r"^(_|\$|//)|^(comment|comments|version|schema|note|notes|description)$", re.I)
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I)

MUST, REVIEW, INFO = "must-fix", "review", "info"


def finding(code, severity, text):
    return {"code": code, "severity": severity, "text": text}


def load(path):
    """-> (exists, data, error)"""
    if not os.path.isfile(path):
        return False, None, None
    try:
        with open(path, encoding="utf-8-sig") as f:
            return True, json.load(f), None
    except (OSError, ValueError) as e:
        return True, None, str(e)


def items_of(value):
    return value if isinstance(value, list) else [value]


def value_problems(key, value):
    """Plain-words problems with one tier value (C2 / C3 shape rules)."""
    out = []
    if isinstance(value, list):
        if key != "pure":
            return [f"a list is only allowed for pure, not for {key}"]
        if not value:
            return ["the list is empty: pure needs at least one candidate"]
    for i, it in enumerate(items_of(value)):
        who = f"{key}[{i}]" if isinstance(value, list) else key
        if not isinstance(it, dict):
            out.append(f"{who} is not an object with model and run")
            continue
        model = it.get("model")
        if not isinstance(model, str) or not model.strip():
            out.append(f"{who} has no model name")
        run = it.get("run")
        if run not in RUNS:
            out.append(f"{who} run must be agent or cli, not {run!r}")
        elif run == "cli":
            if it.get("cli") not in CLIS:
                out.append(f"{who} runs through a CLI but cli is not one of {', '.join(CLIS)}")
        elif "cli" in it:
            out.append(f"{who} has a cli field although run is agent: the cli field is only for run: cli")
        if key == "advanced" and run in RUNS and run != "agent":
            out.append("advanced must have run: agent")
        extra = sorted(k for k in it if k not in ("model", "run", "cli"))
        if extra:
            out.append(f"{who} has unknown fields {extra}: only model, run and cli belong in a value")
    return out


def forbidden(model, provider_sep=None):
    low = model.lower()
    if re.match(r"^byok:", model, re.I):
        return "a byok: key"
    if UUID.search(model):
        return "a UUID"
    # The secret-word scan covers the model part only where the provider separator is
    # known: a provider name may legitimately carry "token" or "sk-" (2026-12-15).
    part = model.split(provider_sep, 1)[1] if provider_sep and provider_sep in model else model
    low = part.lower()
    if "sk-" in low or "token" in low:
        return "something that looks like a secret (sk- or token)"
    return None


def agent_models(data):
    """(key, model) for every run: agent value with a model name."""
    out = []
    for key, value in data.items():
        for it in items_of(value):
            if isinstance(it, dict) and it.get("run") == "agent" and isinstance(it.get("model"), str):
                out.append((key, it["model"]))
    return out


def all_models(data):
    return [(key, it["model"]) for key, value in data.items() for it in items_of(value)
            if isinstance(it, dict) and isinstance(it.get("model"), str)]


def check_file(data, code, label, global_data=None):
    """Key and value rules shared by both files. `global_data` set: override rules (C3)."""
    out = []
    for key in data:
        if COMMENTISH.search(key):
            out.append(finding("C2" if code == "C1" else "C3", MUST,
                               f"{label} holds the comment or version key '{key}': the file holds only the tier mapping, delete it"))
        elif key not in KEYS:
            out.append(finding(code, MUST,
                               f"unknown key '{key}' in {label}: ask the user on a card whether to delete or rename it"))
    vcode = "C2" if code == "C1" else "C3"
    for key in KEYS:
        if key not in data:
            continue
        for p in value_problems(key, data[key]):
            out.append(finding(vcode, MUST, f"{label}: {p}"))
        if global_data is not None and key in global_data and data[key] == global_data[key]:
            out.append(finding("C3", MUST, f"{label}: '{key}' equals the global value: delete it from the override"))
    return out


def run_checks(global_path, override_path, pool_path, provider_sep=None):
    findings = []
    g_exists, g_data, g_err = load(global_path)
    o_exists, o_data, o_err = (False, None, None) if override_path is None else load(override_path)
    report = {"global": {"path": global_path, "exists": g_exists},
              "override": {"path": override_path, "exists": o_exists}, "findings": findings}

    if not g_exists:
        findings.append(finding("C1", MUST, "global tier file missing: fill it with the user's picks, asked on a card"))
    elif g_err or not isinstance(g_data, dict):
        findings.append(finding("C1", MUST, f"global tier file is not a JSON object ({g_err or 'wrong top-level type'}): fix it, asked on a card"))
        g_data = None
    else:
        for key in KEYS:
            if key not in g_data:
                findings.append(finding("C1", MUST, f"missing key '{key}' in the global tier file: fill it with the user's pick, asked on a card"))
        findings += check_file(g_data, "C1", "the global tier file")

    if override_path is not None:
        if not o_exists:
            findings.append(finding("C3", INFO, "project follows the global file (no override file)"))
        elif o_err or not isinstance(o_data, dict):
            findings.append(finding("C3", MUST, f"project override is not a JSON object ({o_err or 'wrong top-level type'})"))
            o_data = None
        else:
            findings += check_file(o_data, "C3", "the project override", g_data)
            if not o_data:
                findings.append(finding("C3", MUST, "the project override is empty: delete the file"))

    files = [("the global tier file", g_data), ("the project override", o_data)]
    for label, data in files:
        if not isinstance(data, dict):
            continue
        for key, model in all_models(data):
            shape = forbidden(model, provider_sep)
            if shape:
                findings.append(finding("C4", MUST, f"{label}: the model of '{key}' looks like {shape}: replace it with a display name; if already committed, treat it as a leak and report"))

    if pool_path:
        try:
            with open(pool_path, encoding="utf-8-sig") as f:
                pool = json.load(f)
            if not isinstance(pool, list) or not all(isinstance(p, str) for p in pool):
                raise ValueError("not a list of model ids")
        except (OSError, ValueError) as e:
            findings.append(finding("C4", MUST, f"pool file could not be read ({e}): the model names are not checked"))
            pool = None
        if pool is not None:
            for label, data in files:
                if isinstance(data, dict):
                    for key, model in agent_models(data):
                        if model not in pool:
                            findings.append(finding("C4", MUST, f"{label}: model '{model}' of '{key}' is not in the agent's pool: do not guess, replace it through a three-choice card"))
            if provider_sep:
                # C5: group the pool by model name; a dispatched model offered by several
                # providers goes to the user on a card before every dispatch (advanced is
                # the running chat, not a dispatch, and stays out).
                groups = {}
                for pid in pool:
                    if provider_sep in pid:
                        provider, model_part = pid.split(provider_sep, 1)
                        groups.setdefault(model_part, set()).add(provider)
                effective = dict(g_data) if isinstance(g_data, dict) else {}
                if isinstance(o_data, dict):
                    effective.update(o_data)
                seen = set()
                for key in ("pure", "fallback"):
                    for it in items_of(effective.get(key)):
                        if not (isinstance(it, dict) and it.get("run") == "agent" and isinstance(it.get("model"), str)):
                            continue
                        model = it["model"]
                        if (key, model) in seen or provider_sep not in model:
                            continue
                        seen.add((key, model))
                        providers = groups.get(model.split(provider_sep, 1)[1], set())
                        if len(providers) > 1:
                            findings.append(finding("C5", REVIEW,
                                                    f"model '{model}' of '{key}' is offered by {len(providers)} providers "
                                                    f"({', '.join(sorted(providers))}): ask the user on a card which provider this dispatch uses, "
                                                    "one option per provider, and dispatch only after the answer; the ask repeats every dispatch"))
    else:
        findings.append(finding("C4", REVIEW, "model names not checked against the pool (pass --pool)"))
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--agent", required=True)
    ap.add_argument("--project")
    ap.add_argument("--global", dest="global_path")
    ap.add_argument("--override-rel")
    ap.add_argument("--pool")
    ap.add_argument("--provider-sep", dest="provider_sep")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    skill_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    global_path = a.global_path or os.path.join(skill_dir, "tier-models.json")
    rel = a.override_rel or f".{a.agent}/tier-models.json"
    override = os.path.normpath(os.path.join(a.project, rel)) if a.project else None
    report = run_checks(global_path, override, a.pool, a.provider_sep)
    if a.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        for f in report["findings"]:
            print(f"[{f['severity']}] {f['code']}: {f['text']}")
        if not any(f["severity"] != INFO for f in report["findings"]):
            print("OK")
    return 1 if any(f["severity"] == MUST for f in report["findings"]) else 0


if __name__ == "__main__":
    sys.exit(main())
