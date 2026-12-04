"""Lab 8 — self-check for an individual submission (run before sending the PR link to the LMS).

    python submissions/lab08/check.py long_th        # one member, detailed
    python submissions/lab08/check.py --all          # every member, one line each (Tech Lead)

Run it with the Lab 8 venv (``lab08/starter/.venv``) so that H1 can import what it tests. Exit code 0 = all pass.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PRACTICE = ROOT / "lab08" / "practice"
MEMBERS = ["long_th", "vy_th", "truyen_lp", "nhat_npm", "nhat_dm", "han_htg", "dieu_sp"]
FORBIDDEN = {".env", ".venv", "venv", "assistant.db"}
HAPPY_TESTS = ["test_average_happy", "test_top_n_happy", "test_add_grade_happy", "test_letter"]
BUGS = ["test_bug1", "test_bug2", "test_bug3"]
OUTCOME = re.compile(r"^(PASSED|FAILED|ERROR) \S+?::(\w+)", re.M)
PLACEHOLDER = re.compile(r"^_*$")
MIN_WORDS = 8


@dataclass
class Item:
    task: str
    ok: bool
    detail: str


def run(cmd: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=False)


def run_pytest(folder: Path, test_file: str, *extra: str) -> subprocess.CompletedProcess[str]:
    """Run pytest in `folder` WITHOUT the repo-root config: its pythonpath ["."] would put the repo's own (Lab 3)
    assistant_core ahead of the one installed in the Lab 8 venv (lab08/starter/src)."""
    with tempfile.TemporaryDirectory() as tmp:
        ini = Path(tmp) / "pytest.ini"
        ini.write_text("[pytest]\n", encoding="utf-8")
        cmd = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(ini), "--rootdir", str(folder)]
        return run([*cmd, *extra, test_file], folder)


def pytest_outcomes(folder: Path, test_file: str) -> dict[str, str]:
    """Run one test file; return {test function: PASSED / FAILED}. A parametrized test fails if any case fails."""
    proc = run_pytest(folder, test_file, "-rA")
    outcomes: dict[str, str] = {}
    for status, name in OUTCOME.findall(proc.stdout):
        if outcomes.get(name) != "FAILED":
            outcomes[name] = "PASSED" if status == "PASSED" else "FAILED"
    return outcomes


def check_warmup(folder: Path) -> Item:
    name = "Warm-up BUG-1..3"
    practice = folder / "practice"
    test, impl = practice / "test_grades_utils.py", practice / "grades_utils.py"
    if not test.exists() or not impl.exists():
        return Item(name, False, "practice/grades_utils.py or test_grades_utils.py missing (copy lab08/practice/)")
    source = test.read_text(encoding="utf-8")
    missing_happy = [t for t in HAPPY_TESTS if f"def {t}(" not in source]
    if missing_happy:
        return Item(name, False, f"keep the happy-path tests ({', '.join(missing_happy)} missing)")

    outcomes = pytest_outcomes(practice, "test_grades_utils.py")
    per_bug = {bug: [t for t in outcomes if t.startswith(bug)] for bug in BUGS}
    problems = [f"no {bug}_... test" for bug, tests in per_bug.items() if not tests]
    failing = sorted(t for t, s in outcomes.items() if s != "PASSED")
    if failing:
        problems.append(f"failing: {', '.join(failing)}")
    passed = sum(s == "PASSED" for s in outcomes.values())
    if passed < 7:
        problems.append(f"{passed} tests pass, need 7")
    if problems:
        return Item(name, False, "; ".join(problems))

    # A regression test must guard its bug: run the same tests against the ORIGINAL buggy module.
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(PRACTICE / "grades_utils.py", tmp)
        shutil.copy(test, tmp)
        old = pytest_outcomes(Path(tmp), "test_grades_utils.py")
    not_guarding = [bug for bug, tests in per_bug.items() if all(old.get(t) == "PASSED" for t in tests)]
    if not_guarding:
        return Item(name, False, f"{', '.join(not_guarding)} also passes on the original buggy code, "
                                 "so it does not reproduce the bug")
    return Item(name, True, f"{passed} passed; every bug test fails on the original code")


def check_h1(folder: Path) -> Item:
    name = "H1 prove or replace"
    path = folder / "test_h1.py"
    if not path.exists():
        return Item(name, False, "test_h1.py missing")
    m = re.search(r"^Function under test:\s*(\S+)", path.read_text(encoding="utf-8"), re.M)
    if not m or PLACEHOLDER.match(m.group(1)):
        return Item(name, False, "fill in 'Function under test:' in the docstring")
    proc = run_pytest(folder, "test_h1.py")
    passed = int(p.group(1)) if (p := re.search(r"(\d+) passed", proc.stdout)) else 0
    if proc.returncode != 0:
        tail = proc.stdout.strip().splitlines()[-1:] or ["no output"]
        return Item(name, False, f"pytest test_h1.py is not green ({tail[0]}); fix the function or the import")
    if passed < 5:
        return Item(name, False, f"{passed} tests, need at least 5")
    return Item(name, True, f"{m.group(1)}: {passed} passed")


def check_h2(folder: Path) -> Item:
    name = "H2 reading"
    path = folder / "h2_reading.md"
    if not path.exists():
        return Item(name, False, "h2_reading.md missing")
    answers = re.findall(r"^\*\*\d\..*?\*\*\s*(.*)$", path.read_text(encoding="utf-8"), re.M)
    short = [i + 1 for i, a in enumerate(answers) if PLACEHOLDER.match(a.strip()) or len(a.split()) < MIN_WORDS]
    if len(answers) != 2:
        return Item(name, False, f"{len(answers)} answers, the template has 2 — do not delete the bold questions")
    if short:
        return Item(name, False, f"answer {', '.join(map(str, short))} empty or under {MIN_WORDS} words")
    return Item(name, True, "2 sentences")


def check_hygiene(folder: Path) -> Item:
    found = {p.name for p in folder.rglob("*") if p.name in FORBIDDEN or p.suffix == ".db"}
    tracked = run(["git", "ls-files", "--", str(folder)], ROOT).stdout.split()
    found |= {Path(t).name for t in tracked if Path(t).name in FORBIDDEN or t.endswith(".db")}
    return Item("hygiene", not found, f"remove: {', '.join(sorted(found))}" if found else "no .env / .venv / *.db")


def check_member(member: str) -> list[Item]:
    folder = HERE / member
    if not folder.is_dir():
        raise SystemExit(f"no folder {folder}")
    return [check_warmup(folder), check_h1(folder), check_h2(folder), check_hygiene(folder)]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("member", nargs="?", choices=MEMBERS)
    ap.add_argument("--all", action="store_true", help="summarise every member")
    args = ap.parse_args(argv)
    if not args.member and not args.all:
        ap.error("give a member name or --all")
    if args.all:
        print("| member | warm-up | H1 | H2 | hygiene |\n|---|---|---|---|---|")
        results = {m: check_member(m) for m in MEMBERS}
        for m, items in results.items():
            print(f"| {m} | " + " | ".join("✅" if i.ok else "❌" for i in items) + " |")
        return 0 if all(i.ok for items in results.values() for i in items) else 1
    items = check_member(args.member)
    print(f"Lab 8 — {args.member}\n")
    for it in items:
        print(f"  [{'PASS' if it.ok else 'FAIL'}] {it.task:<22} {it.detail}")
    return 0 if all(i.ok for i in items) else 1


if __name__ == "__main__":
    sys.exit(main())
