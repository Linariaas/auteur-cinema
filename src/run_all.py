import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SCRIPTS = [
    "analyze.py",
    "numpy_analysis.py",
    "visualize.py",
    "save_results.py",
    "validate_data.py",
]


def run_script(script):
    script_path = ROOT / "src" / script

    print(f"\n{'=' * 50}")
    print(f"ЗАПУСК: {script}")
    print("=" * 50)

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=ROOT,
        check=True
    )


def main():
    for script in SCRIPTS:
        run_script(script)

    print("\nВсе этапы проекта успешно выполнены.")


if __name__ == "__main__":
    main()