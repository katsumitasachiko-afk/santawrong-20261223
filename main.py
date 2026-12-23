from pathlib import Path
import os

ENTRY = "Ho, ho, oh dear! Sorry I left you a chew toy instead of a bike, Max. I had 2 Maxes on my sleigh route, and only 1 came when I whistled."


def main():
    """Write the fixed contest line as UTF-8 text with one trailing LF."""
    output = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output, exist_ok=True)
    (Path(output) / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
