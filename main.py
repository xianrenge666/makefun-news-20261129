"""Write the self-contained Sunday edition in the Make.fun sandbox."""

import os
from pathlib import Path


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    artwork = Path(__file__).resolve().with_name("front-page.png")
    (output / "entry.png").write_bytes(artwork.read_bytes())


if __name__ == "__main__":
    main()
