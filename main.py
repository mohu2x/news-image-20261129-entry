import os
import sys
from pathlib import Path
from shutil import copyfile


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUT_DIR", "/output")))
    asset = Path(__file__).resolve().with_name("asset.png")
    destination = output_dir / "entry.png"

    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        copyfile(asset, destination)
    except OSError as error:
        print(f"Could not copy {asset} to {destination}: {error.strerror or error}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
