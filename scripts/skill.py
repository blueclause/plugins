"""Check the released skill, or sync it explicitly. Run by the maintainer only."""
import argparse
from pathlib import Path
from urllib.request import urlopen

# blueclause/skills v1.0.3
REVISION = "5452be1d104a0e7e0fd9ea8ca8020145e0ca00a5"
SKILL = "skills/contract-management/SKILL.md"
ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="Replace the bundled skill")
    args = parser.parse_args()
    url = f"https://raw.githubusercontent.com/blueclause/skills/{REVISION}/{SKILL}"
    with urlopen(url, timeout=20) as response:
        released = response.read()
    if not released.startswith(b"---\nname: contract-management\n"):
        raise SystemExit("Expected the contract-management skill at the pinned revision.")
    bundled = ROOT / SKILL
    if args.sync:
        bundled.write_bytes(released)
    if bundled.read_bytes() != released:
        raise SystemExit("Skill differs from the release. Review changes before using --sync.")
    print(f"{SKILL} matches blueclause/skills at {REVISION}.")


if __name__ == "__main__":
    main()
