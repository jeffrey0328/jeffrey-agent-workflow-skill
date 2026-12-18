#!/usr/bin/env python3
"""Check the workflow hub: every cited path exists, every reference is routed, no hub-only citation.

When: after any edit to SKILL.md or references/ (references/corrections.md; referenced by
references/startup-and-layout.md § Layout).

    python scripts/check_hub.py [SKILL_DIR]

Exit 0: clean; exit 1: findings.
"""
import pathlib
import re
import sys

PATH = re.compile(r"`((?:references|examples|scripts|memory)/[^`<>{}\s]+)`")
CROSS = re.compile(r"`((?:jeffrey-[a-z0-9-]+-skill|stride-[a-z0-9-]+)/[^`<>{}\s]+)`")
HUB_CITE = re.compile(r"hub §")
SKILL_SECTION = re.compile(r"`SKILL\.md`\s*§\s*([A-Za-z][A-Za-z0-9 -]*?)(?=[`+.;,)])")
H2 = re.compile(r"^##\s+(.+?)\s*$", re.M)


def frontmatter_field(text, field):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    block = text[3:end]
    m = re.search(rf"^{field}:\s*(.*)$", block, re.M)
    if not m:
        return None
    value = m.group(1).strip()
    if value in (">", "|", ">-", "|-"):
        lines = []
        for line in block[m.end():].splitlines():
            if line.startswith((" ", "\t")):
                lines.append(line.strip())
            elif line.strip():
                break
        value = " ".join(lines)
    return value.strip("'\"")


def strip_frontmatter(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:]
    return text


def check(root):
    root = pathlib.Path(root)
    findings = []
    skill_md = root / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    desc = frontmatter_field(text, "description") or ""
    head = re.sub(r"\s+", " ", desc).strip()[:300]
    if not re.search(r"\bload\b", head, re.I):
        findings.append("description: first 300 characters do not state a load trigger")
    if not re.search(r"\bsync\b", head, re.I):
        findings.append("description: first 300 characters do not name the sync precondition")
    body = strip_frontmatter(text)
    headings = {h.split("›")[-1].strip() for h in H2.findall(body)}
    cited = set()
    for m in PATH.finditer(body):
        target = m.group(1)
        if "*" in target or "{" in target or "<" in target:
            continue
        cited.add(target)
        if not (root / target).exists():
            findings.append(f"cited path missing: {target}")
    for m in CROSS.finditer(body):
        target = m.group(1)
        if "*" in target or "{" in target:
            continue
        if not (root.parent / target).exists():
            findings.append(f"cited path missing: {target}")
    refs_dir = root / "references"
    if refs_dir.is_dir():
        for ref in sorted(refs_dir.glob("*.md")):
            rel = f"references/{ref.name}"
            if rel in cited:
                continue
            # a longer cited stem (e.g. references/git-workflow.md § Git workflow) counts as routed
            if any(c == rel or c.endswith("/" + ref.name) for c in cited):
                continue
            findings.append(f"orphan reference not routed by SKILL.md: {rel}")
        for ref in sorted(refs_dir.glob("*.md")):
            if ref.name == "cross-reference.md":
                continue
            t = ref.read_text(encoding="utf-8")
            for i, line in enumerate(t.splitlines(), 1):
                if HUB_CITE.search(line):
                    findings.append(f"{rel}:{i}: hub-only citation 'hub §' — cite the target file directly")
                for m in SKILL_SECTION.finditer(line):
                    section = m.group(1).strip()
                    if section and section not in headings:
                        findings.append(f"{rel}:{i}: cites SKILL.md § {section}, which the hub does not have")
    return findings


def main(argv=None):
    root = pathlib.Path((argv or sys.argv[1:] or [pathlib.Path(__file__).resolve().parents[1]])[0])
    findings = check(root)
    for f in findings:
        print(f)
    if not findings:
        print(f"{root.name}: hub OK")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
