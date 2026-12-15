#!/usr/bin/env python3
"""Validate contributor files and rebuild CONTRIBUTORS.md (standard library only).

Usage:
  python3 instructor/build_contributors.py          rebuild the table
  python3 instructor/build_contributors.py --check  validate files only
"""
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "06-collaboration-challenge"
FIELDS = ("Name", "Year", "Domain", "GitHub")
START, END = "<!-- contributors:start -->", "<!-- contributors:end -->"
USERNAME = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")


def parse(path):
    text = path.read_text(encoding="utf-8-sig")
    row = {}
    for field in FIELDS:
        match = re.search(rf"^- \*\*{field}:\*\*[ \t]*(.+)$", text, re.M)
        if not match:
            raise ValueError(f"missing field '{field}'")
        row[field] = match.group(1).strip()
    user = row["GitHub"].lstrip("@")
    if not USERNAME.match(user):
        raise ValueError("GitHub field is not a valid username")
    if user.lower() != path.stem.lower():
        raise ValueError("file name must match the GitHub username")
    if any("YOUR-" in value for value in row.values()):
        raise ValueError("replace the YOUR- placeholders")
    return row


def clean(value):
    """Stop a value from breaking the table or injecting links or HTML."""
    return re.sub(r"([|\[\]<>`])", r"\\\1", value)


def main():
    rows, errors = [], []
    for path in sorted((BASE / "contributors").glob("*.md")):
        if path.name == "README.md":
            continue
        try:
            rows.append(parse(path))
        except (ValueError, UnicodeDecodeError) as error:
            errors.append(f"{path.name}: {error}")

    for error in errors:
        print("ERROR", error)

    if "--check" not in sys.argv:
        lines = ["| Name | Year | Domain | GitHub |", "|---|---|---|---|"]
        for row in sorted(rows, key=lambda r: r["Name"].lower()):
            user = row["GitHub"].lstrip("@")
            lines.append(
                f"| {clean(row['Name'])} | {clean(row['Year'])} | {clean(row['Domain'])} "
                f"| [@{user}](https://github.com/{user}) |"
            )
        target = BASE / "CONTRIBUTORS.md"
        head, rest = target.read_text(encoding="utf-8").split(START)
        tail = rest.split(END)[1]
        table = "\n".join(lines)
        target.write_text(f"{head}{START}\n{table}\n{END}{tail}", encoding="utf-8")

    print(f"{len(rows)} valid, {len(errors)} with problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
