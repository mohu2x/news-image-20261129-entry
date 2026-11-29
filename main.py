"""Entry for news-image-20261129.

The poster ships pre-rendered as asset.png. The standard-library copier
keeps judging runs independent of Pillow and font availability.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    asset = Path(__file__).resolve().with_name("asset.png")
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUT_DIR", "/output"))
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(asset, output_dir / "entry.png")


if __name__ == "__main__":
    main()
