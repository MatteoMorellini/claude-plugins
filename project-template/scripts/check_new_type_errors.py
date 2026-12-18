"""Fail when pyright reports type errors that are not in the recorded baseline.

Existing errors in legacy code are recorded once in `.pyright-baseline.json`; afterwards only *new*
errors fail the check, so changes are never blocked by problems they didn't introduce.

Usage:
    uv run python scripts/check_new_type_errors.py                    # check files changed on this branch
    uv run python scripts/check_new_type_errors.py path/a.py path/b.py  # check specific files
    uv run python scripts/check_new_type_errors.py --update-baseline  # record current errors (whole project)

Exit codes: 0 = no new errors, 1 = new errors (listed on stderr), 2 = pyright could not run.
"""

import argparse
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import NotRequired, TypedDict

BASELINE_PATH = Path(".pyright-baseline.json")
DEFAULT_BASE_REF = "origin/main"

type ErrorKey = tuple[str, str, str]  # (relative file, rule, message)


class _Position(TypedDict):
    line: int
    character: int


class _Range(TypedDict):
    start: _Position
    end: _Position


class _Diagnostic(TypedDict):
    file: str
    severity: str
    message: str
    range: _Range
    rule: NotRequired[str]


class _BaselineEntry(TypedDict):
    file: str
    rule: str
    message: str
    count: int


#######################################################################################
# PRIVATE FUNCTIONS
#######################################################################################


def _git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def _changed_python_files() -> list[str]:
    """Python files changed on this branch (committed or not), plus untracked ones."""
    base_ref = os.environ.get("BASE_REF", DEFAULT_BASE_REF)
    try:
        base = _git("merge-base", "HEAD", base_ref).strip()
    except subprocess.CalledProcessError:
        base = _git("rev-parse", "HEAD").strip()
    changed = _git("diff", "--name-only", "--diff-filter=d", base, "--", "*.py").split()
    untracked = _git("ls-files", "--others", "--exclude-standard", "--", "*.py").split()
    return sorted(set(changed) | set(untracked))


def _run_pyright(files: list[str]) -> list[_Diagnostic]:
    """Run pyright on the given files (whole project if empty) and return its error diagnostics."""
    result = subprocess.run(["pyright", "--outputjson", *files], capture_output=True, text=True)
    try:
        report = json.loads(result.stdout)
    except json.JSONDecodeError:
        sys.stderr.write(f"pyright did not return JSON:\n{result.stdout}\n{result.stderr}\n")
        raise SystemExit(2) from None
    diagnostics: list[_Diagnostic] = report.get("generalDiagnostics", [])
    return [d for d in diagnostics if d["severity"] == "error"]


def _relative(path: str) -> str:
    try:
        return Path(path).resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return Path(path).as_posix()


def _key(diagnostic: _Diagnostic) -> ErrorKey:
    # Line numbers are left out on purpose: they shift with every edit above the error.
    return (_relative(diagnostic["file"]), diagnostic.get("rule", ""), diagnostic["message"])


def _load_baseline() -> Counter[ErrorKey]:
    if not BASELINE_PATH.exists():
        return Counter()
    entries: list[_BaselineEntry] = json.loads(BASELINE_PATH.read_text())["errors"]
    return Counter({(e["file"], e["rule"], e["message"]): e["count"] for e in entries})


def _write_baseline(errors: Counter[ErrorKey]) -> None:
    entries: list[_BaselineEntry] = [
        {"file": file, "rule": rule, "message": message, "count": count}
        for (file, rule, message), count in sorted(errors.items())
    ]
    BASELINE_PATH.write_text(json.dumps({"errors": entries}, indent=2) + "\n")


#######################################################################################
# PUBLIC INTERFACES
#######################################################################################


def update_baseline() -> int:
    """Record every current pyright error in the project as accepted legacy debt."""
    errors = Counter(_key(d) for d in _run_pyright([]))
    _write_baseline(errors)
    print(f"Baseline written to {BASELINE_PATH}: {sum(errors.values())} errors recorded.")
    return 0


def check(files: list[str]) -> int:
    """Return 1 if the files have pyright errors beyond the baseline, else 0."""
    if not files:
        print("No changed Python files to check.")
        return 0
    diagnostics = _run_pyright(files)
    checked = {_relative(f) for f in files}
    baseline = Counter({k: v for k, v in _load_baseline().items() if k[0] in checked})
    current = Counter(_key(d) for d in diagnostics)
    new = current - baseline
    if not new:
        fixed = sum((baseline - current).values())
        suffix = f" ({fixed} baseline errors fixed; run --update-baseline to record)" if fixed else ""
        print(f"No new type errors in {len(files)} file(s){suffix}.")
        return 0
    sys.stderr.write(f"{sum(new.values())} new type error(s):\n")
    for d in diagnostics:
        if new[_key(d)] > 0:
            new[_key(d)] -= 1
            line = d["range"]["start"]["line"] + 1
            rule = f" [{d['rule']}]" if "rule" in d else ""
            sys.stderr.write(f"  {_relative(d['file'])}:{line}: {d['message']}{rule}\n")
    return 1


def main() -> int:
    """Parse arguments and run the check or the baseline update."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", help="files to check (default: files changed on this branch)")
    parser.add_argument("--update-baseline", action="store_true", help="record current errors as the baseline")
    args = parser.parse_args()
    if args.update_baseline:
        return update_baseline()
    files: list[str] = args.files or _changed_python_files()
    return check([f for f in files if f.endswith(".py") and Path(f).exists()])


if __name__ == "__main__":
    raise SystemExit(main())
