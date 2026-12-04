"""Check that .sqlfluff enforces the guide, in every dialect listed in expected.toml

Run `python examples/check.py [dialect ...]` to check only some dialects.
"""

import json
import os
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


class Expected(TypedDict):
    """What SQLFluff should report for one dialect"""

    bad: dict[str, list[str]]
    good_fails: dict[str, str]


def lint(dialect: str) -> LintResult:
    """Run 'sqlfluff lint' on the examples directory and return the results"""
    out = subprocess.run(
        [sys.executable, "-m", "sqlfluff", "lint", "--dialect", dialect, "--format", "json", "examples"],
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


def get_expected(config: dict, dialect: str) -> Expected:
    """The [bad] and [good_fails] sections, with the dialect's overrides applied"""
    overrides = config.get("overrides", {}).get(dialect, {})
    good_fails = {**config["good_fails"], **overrides.get("good_fails", {})}
    return {
        "bad": {**config["bad"], **overrides.get("bad", {})},
        "good_fails": {code: reason for code, reason in good_fails.items() if reason is not False},
    }


def check(guide: set[str], expected: Expected, found: LintResult) -> list[str]:
    """Compare one dialect's lint results with what is expected"""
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

    return errors


def main() -> int:
    config = tomllib.loads((EXAMPLES / "expected.toml").read_text())
    dialects = sys.argv[1:] or config["dialects"]
    guide = get_guide_codes()
    failed = False
    summary = [
        "| Dialect | Rules enforced | Known false positives | Result |",
        "| --- | --- | --- | --- |",
    ]

    for dialect in dialects:
        expected = get_expected(config, dialect)
        errors = check(guide, expected, lint(dialect))
        covered = sum(1 for c in guide if expected["bad"].get(c))
        print(
            f"{dialect}: {len(guide)} rules, {covered} enforced by SQLFluff, "
            f"{len(expected['good_fails'])} known false positives"
        )
        for error in errors:
            print(f"FAIL {dialect} {error}")
        failed = failed or bool(errors)
        result = f"❌ {len(errors)} failures" if errors else "✅"
        summary.append(f"| {dialect} | {covered} / {len(guide)} | {len(expected['good_fails'])} | {result} |")

    # On GitHub Actions, show the table on the run's summary page.
    if "GITHUB_STEP_SUMMARY" in os.environ:
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as file:
            file.write("## SQLFluff examples\n\n" + "\n".join(summary) + "\n")

    if failed:
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
