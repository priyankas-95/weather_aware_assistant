from __future__ import annotations

from pathlib import Path
import sys

# Ensure src/ is on sys.path so the package imports work when running main.py directly.
ROOT = Path(__file__).parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from assistant import cli


def main() -> None:
    cli.main()


if __name__ == "__main__":
    main()
