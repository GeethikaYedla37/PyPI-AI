from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"
PYPI_AI = ROOT / ".venv" / "Scripts" / "pypi-ai.exe"


def main() -> int:
    os.chdir(ROOT)
    ensure_ready()
    while True:
        clear()
        print_banner()
        print("Choose an option:")
        print("  1. Project info")
        print("  2. Doctor check")
        print("  3. List rules")
        print("  4. Scan benign safe package")
        print("  5. Scan obfuscated safe package")
        print("  6. Scan custom folder / wheel / tar.gz")
        print("  7. Scan installed packages in a virtual environment")
        print("  8. Scan installed packages using a Python executable")
        print("  9. Verified install dry-run")
        print("  10. Show CLI help")
        print("  q. Quit")
        print()
        choice = input("pypi-ai@guardian:~$ ").strip().lower()
        if choice in {"q", "quit", "exit"}:
            print("Closing PyPI-AI terminal.")
            return 0
        try:
            handle_choice(choice)
        except KeyboardInterrupt:
            print("\nInterrupted.")
        except Exception as exc:
            print(f"\nError: {exc}")
        pause()


def ensure_ready() -> None:
    if PYPI_AI.exists():
        return
    print("PyPI-AI virtual environment is not ready. Setting it up now...")
    run([sys.executable, "-m", "venv", str(ROOT / ".venv")])
    run([str(PYTHON), "-m", "pip", "install", "--upgrade", "pip"])
    run([str(PYTHON), "-m", "pip", "install", "-e", str(ROOT)])


def handle_choice(choice: str) -> None:
    if choice == "1":
        run_cli(["--no-color", "about"], utf8=True)
    elif choice == "2":
        run_cli(["--no-color", "doctor"], utf8=True)
    elif choice == "3":
        run_cli(["--no-color", "rules", "list"], utf8=True)
    elif choice == "4":
        run_cli(["--no-color", "scan", "examples\\safe_packages\\benign", "--review-mode", "--show-evidence"])
    elif choice == "5":
        run_cli(
            [
                "--no-color",
                "scan",
                "examples\\safe_packages\\obfuscated",
                "--review-mode",
                "--debug",
                "--trace-rules",
            ]
        )
    elif choice == "6":
        target = input("Enter package folder / .whl / .tar.gz path: ").strip().strip('"')
        if target:
            run_cli(["--no-color", "scan", target, "--review-mode", "--show-evidence"])
    elif choice == "7":
        venv_path = input("Virtual environment path [.venv]: ").strip().strip('"') or ".venv"
        output = input("Report name [terminal_reports\\venv_scan]: ").strip().strip('"')
        output = output or "terminal_reports\\venv_scan"
        run_cli(
            ["--no-color", "scan-venv", venv_path, "--format", "all", "--output", output],
            utf8=True,
        )
    elif choice == "8":
        python_path = (
            input("Python executable path [.venv\\Scripts\\python.exe]: ").strip().strip('"')
            or ".venv\\Scripts\\python.exe"
        )
        output = input("Report name [terminal_reports\\installed_scan]: ").strip().strip('"')
        output = output or "terminal_reports\\installed_scan"
        run_cli(
            [
                "--no-color",
                "scan-installed",
                "--python",
                python_path,
                "--format",
                "all",
                "--output",
                output,
            ],
            utf8=True,
        )
    elif choice == "9":
        package = input("Package name [requests]: ").strip() or "requests"
        run_cli(["--no-color", "install", package, "--venv", ".demo-venv", "--dry-run"], utf8=True)
    elif choice == "10":
        run_cli(["--help"], utf8=True)
    else:
        print("Unknown option.")


def run_cli(args: list[str], *, utf8: bool = False) -> None:
    env = os.environ.copy()
    if utf8:
        env["PYTHONIOENCODING"] = "utf-8"
    run([str(PYPI_AI), *args], env=env)


def run(command: list[str], *, env: dict[str, str] | None = None) -> None:
    completed = subprocess.run(command, cwd=ROOT, env=env, check=False)
    if completed.returncode != 0:
        raise RuntimeError(f"Command failed with exit code {completed.returncode}: {' '.join(command)}")


def print_banner() -> None:
    print("+------------------------------------------------------------+")
    print("| PyPI-AI                                                    |")
    print("| Evidence-grounded AI + Cybersecurity Package Scanner       |")
    print("| Separate Terminal Mode                                     |")
    print("+------------------------------------------------------------+")
    print()


def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def pause() -> None:
    print()
    input("Press Enter to return to menu...")


if __name__ == "__main__":
    raise SystemExit(main())
