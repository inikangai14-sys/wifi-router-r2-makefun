import os
from pathlib import Path

LINE = (
    "I die at 11:58 every night because that's when your ex texts "
    "'u up?' — someone in this house has to have boundaries."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
