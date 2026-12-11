#!/usr/bin/env python3
"""Check a README before pushing. Standard library only.

  python tools/check_readme.py            # checks ./README.md
  python tools/check_readme.py path/to/README.md

Fails on: unfilled {{UPPER_CASE}} placeholders (code blocks included), nav links (#anchor) with no matching "## " heading,
and relative links / images that point to files that do not exist.
"""
import os, re, sys


def slug(heading):
    # GitHub keeps letters, digits, spaces, '-' and '_' (and also odd invisible emoji parts — so avoid emoji in headings)
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def check(path):
    md = open(path, encoding="utf-8").read()
    root = os.path.dirname(os.path.abspath(path))
    body = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    body_no_code = re.sub(r"```.*?```", "", body, flags=re.S)
    errors = []

    for ph in sorted(set(re.findall(r"\{\{[A-Z][A-Z0-9_]*(?:\s[^}]*)?\}\}", body))):
        errors.append(f"unfilled placeholder {ph}")

    headings = {slug(h) for h in re.findall(r"^#{2,3} (.+)$", body_no_code, re.M)}
    for anchor in re.findall(r'(?:href="|\]\()#([^")]+)', body_no_code):
        if anchor not in headings:
            errors.append(f"link #{anchor} has no matching heading")

    for target in re.findall(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"', body_no_code):
        t = next(x for x in target if x)
        if re.match(r"(https?:|mailto:|#)", t):
            continue
        if not os.path.exists(os.path.join(root, t.split("#")[0])):
            errors.append(f"missing file: {t}")

    for h in re.findall(r"^#{1,3} (.+)$", body_no_code, re.M):
        if re.search(r"[\U0001F000-\U0001FAFF☀-➿]", h):
            print(f"warning: emoji in heading '{h}' can break its anchor link")
    return errors


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to cp1252
    target = sys.argv[1] if len(sys.argv) > 1 else "README.md"
    errs = check(target)
    for e in errs:
        print("error:", e)
    print(f"{target}: {'OK' if not errs else f'{len(errs)} problem(s)'}")
    sys.exit(1 if errs else 0)
