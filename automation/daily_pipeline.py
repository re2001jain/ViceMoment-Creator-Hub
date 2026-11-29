from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
PYTHON = sys.executable

def run(*args):
    subprocess.run([PYTHON, *args], cwd=ROOT, check=True)

def main():
    # Prepare local folders and a blank rights.csv before checking permissions.
    run("automation/setup_folders.py")

    # Stop unless every source has valid permission evidence.
    run("automation/rights_gate.py")

    # Render up to three muted candidate Shorts.
    run(
        "automation/prepare_shorts.py",
        "--input", "input",
        "--output", "output",
        "--count", "3",
        "--duration", "25",
    )

    # Safe default: uploads stay PRIVATE for manual review.
    run("automation/uploader.py", "--folder", "output", "--privacy", "private")

if __name__ == "__main__":
    main()
