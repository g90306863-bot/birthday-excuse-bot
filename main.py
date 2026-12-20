import os
from pathlib import Path


def main():
    # The entry is fixed, and the input directory remains configurable for the runner.
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    del input_dir

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        "I missed your birthday because I put the reminder in my calendar and then confidently ignored the one employee I hired to remember things.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
