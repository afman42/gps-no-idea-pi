import os
from pathlib import Path


ENTRY = (
    "At the next roundabout, take the third exit. "
    "Please allow the horse to finish its lesson."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
