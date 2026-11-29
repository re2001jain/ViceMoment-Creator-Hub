from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ["input", "output", "archive", "logs", "permissions"]

def main():
    for name in FOLDERS:
        (ROOT / name).mkdir(parents=True, exist_ok=True)

    rights = ROOT / "rights.csv"
    template = ROOT / "rights_template.csv"
    if not rights.exists():
        header = template.read_text(encoding="utf-8-sig").splitlines()[0]
        rights.write_text(header + "\n", encoding="utf-8")
        print("Created rights.csv with headers only. Add each source and verify permission yourself.")
    else:
        print("rights.csv already exists; leaving it unchanged.")

    print("ViceMoment folders are ready.")

if __name__ == "__main__":
    main()
