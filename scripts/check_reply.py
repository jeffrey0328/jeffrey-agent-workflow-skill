"""Check a draft reply against the user's reply rules (references/conversation-norms.md).

    python scripts/check_reply.py [--report] [--allow word,word] FILE      # FILE "-" reads stdin

Always: Simplified Chinese prose has no English words (link URLs are ignored).
With --report (every report after a change or a decision): also no backticks, no code file names,
and the shape "what changed" first, then "what is different in practice" with a benefit and a risk or
what the user has to accept.

Exit 0 when clean; exit 1 with one finding per line.
"""
import argparse
import re
import sys

URL = re.compile(r"\]\([^)]*\)|https?://\S+")
WORD = re.compile(r"[A-Za-z][A-Za-z0-9_.-]*")
FILE_NAME = re.compile(r"[\w./\\-]+\.(?:md|py|ts|tsx|js|json|html|css|yml|yaml|toml|sh|ps1|txt)\b")


def check(text, report=False, allow=()):
    findings = []
    prose = URL.sub("", text)
    seen = []
    for w in WORD.findall(prose):
        if w.lower() in allow or w in seen:
            continue
        seen.append(w)
    if seen:
        findings.append("English words in the prose (write them in Chinese): " + ", ".join(seen[:12]))
    if report:
        if "`" in text:
            findings.append("backticks: a report holds no code, commands or identifiers")
        names = sorted(set(m.group(0) for m in FILE_NAME.finditer(prose)))
        if names:
            findings.append("file names (say what the content is): " + ", ".join(names[:8]))
        first, then = text.find("改了什么"), text.find("变化")
        if first < 0 or then < 0 or first > then:
            findings.append('shape: a section "改了什么" (what changed) must come first, then one on the change in practice ("变化")')
        if "好处" not in text:
            findings.append('shape: the practical part must name the benefit ("好处")')
        if "风险" not in text and "接受" not in text:
            findings.append('shape: the practical part must name the risk or what the user has to accept ("风险" or "接受"), or say there is none')
    return findings


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--allow", default="")
    a = ap.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    findings = check(text, a.report, tuple(x.strip().lower() for x in a.allow.split(",") if x.strip()))
    for f in findings:
        print(f)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
