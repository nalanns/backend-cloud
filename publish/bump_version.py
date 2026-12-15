import sys
from pathlib import Path

VERSION_FILE = Path(__file__).resolve().parent.parent / "VERSION"


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python bump_version.py <version>")
    version = sys.argv[1]
    VERSION_FILE.write_text(f"{version}\n")
    print(f"VERSION updated to {version}")


if __name__ == "__main__":
    main()
