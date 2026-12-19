#!/usr/bin/env python3
"""Append validated local events or rank a list of already equally suitable candidates."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import re

HISTORY = Path(__file__).resolve().parent.parent / "memory/model-recommendations.local.jsonl"
TIERS = ("advanced", "pure", "design", "fallback")
EVENTS = ("recommended", "selected", "succeeded", "unavailable", "failed", "rerouted")
REASONS = ("authentication", "permission", "quota", "model", "subscription", "rate_limit", "network", "service", "other")
IDENTIFIER = re.compile(r"[\w./:@+-]{1,160}\Z", re.ASCII)


def identity(item):
    values = tuple(item[key] for key in ("provider", "model", "thinkingLevel"))
    if not all(isinstance(value, str) and IDENTIFIER.fullmatch(value) and
               not re.search(r"byok:|(?:^|/)sk-|[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}", value, re.I)
               for value in values):
        raise ValueError("use catalog provider, model and thinking-level identifiers only")
    return values


def append(path, event, tier, candidate, reason, decision):
    if event not in EVENTS or tier not in TIERS or reason not in (None, *REASONS):
        raise ValueError("invalid event, tier or reason")
    if not re.fullmatch(r"[0-9a-f]{32}", decision):
        raise ValueError("use a fresh random 32-digit hexadecimal decision id")
    provider, model, effort = identity(candidate)
    record = dict(at=datetime.now(timezone.utc).isoformat(), event=event, workTier=tier,
                  decision=decision, provider=provider, model=model, thinkingLevel=effort)
    if reason:
        record["reason"] = reason
    with path.open("ab", buffering=0) as file:
        file.write((json.dumps(record, separators=(",", ":")) + "\n").encode())


def rank(path, tier, candidates):
    counts, recent, seen = Counter(), {}, set()
    try:
        lines = path.read_bytes().splitlines()
    except OSError:
        lines = []
    for line in lines:
        try:
            row = json.loads(line)
            if row["event"] != "selected" or row["workTier"] != tier:
                continue
            key = identity(row)
            stamp = datetime.fromisoformat(row["at"])
            if stamp.tzinfo is None:
                continue
            decision = row["decision"]
            counted = (decision, key)
            if counted in seen:
                continue
            seen.add(counted)
            counts[key] += 1
            recent[key] = max(recent.get(key, 0), stamp.timestamp())
        except (ValueError, KeyError, TypeError, OverflowError):
            continue
    return sorted(candidates, key=lambda item: (-counts[identity(item)], -recent.get(identity(item), 0)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    record = sub.add_parser("record")
    record.add_argument("event", choices=EVENTS)
    record.add_argument("tier", choices=TIERS)
    record.add_argument("decision")
    record.add_argument("provider")
    record.add_argument("model")
    record.add_argument("thinkingLevel")
    record.add_argument("--reason", choices=REASONS)
    order = sub.add_parser("rank")
    order.add_argument("tier", choices=TIERS)
    order.add_argument("candidates", help="JSON array of provider/model/thinkingLevel objects")
    args = parser.parse_args()
    try:
        if args.action == "record":
            append(HISTORY, args.event, args.tier, vars(args), args.reason, args.decision)
        else:
            candidates = json.loads(args.candidates)
            if not isinstance(candidates, list):
                raise ValueError("expected a candidate array")
            print(json.dumps(rank(HISTORY, args.tier, candidates), ensure_ascii=True))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
