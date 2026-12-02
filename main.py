import os
from pathlib import Path

LINE = "Day nine without water, darling: my soil is cracked, my best leaf has fainted, and I now accept apologies only by the watering can."
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_NAME
    output_path.write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
