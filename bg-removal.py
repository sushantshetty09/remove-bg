"""Remove the background from an image.

Usage: python bg-removal.py photo.jpg [-o result.png]
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, UnidentifiedImageError
from rembg import new_session, remove

# rembg's own default model is about 1 GB; this one is far smaller.
DEFAULT_MODEL = "isnet-general-use"


def main():
    parser = argparse.ArgumentParser(description="Remove the background from an image.")
    parser.add_argument("input", type=Path, help="image to process (png, jpg, jpeg, webp)")
    parser.add_argument("-o", "--output", type=Path,
                        help="output PNG (default: <input name>-no-bg.png)")
    parser.add_argument("-m", "--model", default=DEFAULT_MODEL,
                        help=f"rembg model name (default: {DEFAULT_MODEL})")
    args = parser.parse_args()

    output = args.output or args.input.with_name(f"{args.input.stem}-no-bg.png")
    if output.suffix.lower() != ".png":
        parser.error("output must be a .png file, to keep transparency")

    try:
        with Image.open(args.input) as image:
            result = remove(image, session=new_session(args.model))
    except FileNotFoundError:
        sys.exit(f"File not found: {args.input}")
    except UnidentifiedImageError:
        sys.exit(f"Not a supported image: {args.input}")

    result.save(output)
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
