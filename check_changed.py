#!/usr/bin/env python3
"""Run local checks for task solutions changed since HEAD."""

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def git_paths(*args: str) -> set[Path]:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
    )
    return {
        ROOT / item.decode("utf-8", errors="surrogateescape")
        for item in result.stdout.split(b"\0")
        if item
    }


def allowed_files(task_dir: Path) -> set[str]:
    """Read the simple allow_change list without requiring a YAML package."""
    result: set[str] = set()
    in_allow_change = False

    for line in (task_dir / ".task.yml").read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped == "allow_change:":
            in_allow_change = True
            continue
        if in_allow_change and stripped.startswith("-"):
            result.add(stripped.removeprefix("-").strip().strip("'\""))
        elif in_allow_change and stripped and not line.startswith("    "):
            break

    return result


def changed_solutions() -> list[Path]:
    tracked = git_paths("diff", "--name-only", "-z", "HEAD", "--")
    untracked = git_paths("ls-files", "--others", "--exclude-standard", "-z", "--")
    candidates = tracked | untracked

    solutions = []
    for path in candidates:
        task_config = path.parent / ".task.yml"
        if path.is_file() and task_config.is_file() and path.name in allowed_files(path.parent):
            solutions.append(path)
    return sorted(solutions)


def tool_command(tool: str) -> list[str]:
    venv_tool = ROOT / ".venv" / "bin" / tool
    if venv_tool.is_file():
        return [str(venv_tool)]
    if executable := shutil.which(tool):
        return [executable]
    if uv := shutil.which("uv"):
        return [uv, "run", tool]
    raise RuntimeError(f"Не найден {tool}. Выполните: uv sync --extra test --extra lint")


def run_check(label: str, command: list[str], cwd: Path) -> bool:
    print(f"\n[{label}] {' '.join(command)}", flush=True)
    return subprocess.run(command, cwd=cwd, check=False).returncode == 0


def main() -> int:
    try:
        solutions = changed_solutions()
    except (OSError, subprocess.CalledProcessError, RuntimeError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 2

    if not solutions:
        print("Незакоммиченных файлов решений не найдено.")
        return 0

    try:
        ruff = tool_command("ruff")
        mypy = tool_command("mypy")
        pytest = tool_command("pytest")
    except RuntimeError as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 2

    all_passed = True
    for solution in solutions:
        task_dir = solution.parent
        relative_task = task_dir.relative_to(ROOT)
        print(f"\n{'=' * 72}\nЗадача: {relative_task}\nФайл: {solution.name}")

        checks = (
            ("ruff", [*ruff, "check", solution.name]),
            ("ruff format", [*ruff, "format", "--check", solution.name]),
            ("mypy", [*mypy, "--strict", solution.name]),
            ("pytest", [*pytest, "-q", "test_public.py"]),
        )
        for label, command in checks:
            all_passed = run_check(label, command, task_dir) and all_passed

    print("\nВсе проверки пройдены." if all_passed else "\nЕсть ошибки в проверках.")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
