"""Check that .sqlfluff enforces the guide"""

import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import TypedDict

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"


class LintResult(TypedDict):
    """Result of linting the examples directory"""

    good: dict[str, set[str]]
    bad: dict[str, set[str]]


def lint() -> LintResult:
    """Run 'sqlfluff lint' on the examples directory and return the results"""
    out = subprocess.run(
        [sys.executable, "-m", "sqlfluff", "lint", "--format", "json", "examples"],
        check=False,
        cwd=ROOT,
        capture_output=True,
        text=True,
    )

    try:
        files = json.loads(out.stdout)
    except json.JSONDecodeError:
        sys.exit(f"sqlfluff failed:\n{out.stderr}")

    found: LintResult = {"good": {}, "bad": {}}
    for file in files:
        path = Path(file["filepath"])
        found[path.parent.name][path.stem] = {v["code"] for v in file["violations"]}
    return found


def get_guide_codes() -> set[str]:
    """Return the set of rule codes mentioned in the guide"""
    return {
        m
        for md in (ROOT / "guide").glob("*.md")
        for m in re.findall(r"^## ([A-Z]{3}-\d{2})", md.read_text(), re.MULTILINE)
    }


def main() -> int:
    expected = tomllib.loads((EXAMPLES / "expected.toml").read_text())
    guide = get_guide_codes()
    found = lint()
    errors: list[str] = []

    for kind in ("good", "bad"):
        files = set(found[kind])
        errors += [f"{kind}/{c}.sql: missing" for c in sorted(guide - files)]
        errors += [f"{kind}/{c}.sql: no such rule in guide/" for c in sorted(files - guide)]

    errors += [f"expected.toml: no [bad] entry for {c}" for c in sorted(guide - set(expected["bad"]))]

    for code in sorted(guide):
        hits = found["good"].get(code, set())
        if code in expected["good_fails"]:
            if not hits:
                errors.append(f"good/{code}.sql: passes now, remove it from [good_fails]")
        elif hits:
            errors.append(f"good/{code}.sql: flagged by {', '.join(sorted(hits))}")

        wanted = set(expected["bad"].get(code, []))
        hits = found["bad"].get(code, set())
        if wanted and not wanted & hits:
            got = ", ".join(sorted(hits)) or "nothing"
            errors.append(f"bad/{code}.sql: expected {', '.join(sorted(wanted))}, got {got}")

    covered = sum(1 for c in guide if expected["bad"].get(c))
    print(f"{len(guide)} rules, {covered} enforced by SQLFluff, {len(expected['good_fails'])} known false positives")
    for error in errors:
        print(f"FAIL {error}")

    if errors:
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
