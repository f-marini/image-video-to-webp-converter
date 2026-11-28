#!/usr/bin/env python3
"""Convert images (PNG, JPEG, BMP, TIFF, GIF) to WebP format."""
import argparse
import sys
from pathlib import Path

from PIL import Image

SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif", ".gif"}


def parse_args():
    parser = argparse.ArgumentParser(description="Batch convert images to WebP.")
    parser.add_argument(
        "input", nargs="?", default="images",
        help="Folder containing images to convert (default: images)",
    )
    parser.add_argument(
        "-o", "--output", default=None,
        help="Folder to save WebP files to (default: <input>/webp)",
    )
    parser.add_argument(
        "-q", "--quality", type=int, default=90,
        help="WebP quality, 0-100 (default: 90)",
    )
    parser.add_argument(
        "--lossless", action="store_true",
        help="Use lossless WebP compression instead of the quality setting",
    )
    parser.add_argument(
        "-r", "--recursive", action="store_true",
        help="Also convert images in subfolders",
    )
    return parser.parse_args()


def find_images(input_folder: Path, recursive: bool):
    glob = input_folder.rglob if recursive else input_folder.glob
    for path in sorted(glob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            yield path


def main():
    args = parse_args()
    input_folder = Path(args.input)

    if not input_folder.is_dir():
        print(f"ERROR: input folder '{input_folder}' does not exist.")
        sys.exit(1)

    output_folder = Path(args.output) if args.output else input_folder / "webp"
    output_folder.mkdir(parents=True, exist_ok=True)

    images = list(find_images(input_folder, args.recursive))
    if not images:
        print(f"No supported images found in '{input_folder}'.")
        return

    print(f"Converting {len(images)} image(s) from '{input_folder}' to WebP...")

    converted, failed = 0, 0
    for image_path in images:
        output_file = output_folder / f"{image_path.stem}.webp"
        try:
            with Image.open(image_path) as image:
                if image.mode not in ("RGB", "RGBA"):
                    image = image.convert("RGBA" if "A" in image.mode or image.mode == "P" else "RGB")
                save_kwargs = {"lossless": True} if args.lossless else {"quality": args.quality}
                image.save(output_file, "WEBP", **save_kwargs)
            print(f"  Converted: {image_path.name} -> {output_file.name}")
            converted += 1
        except Exception as exc:
            print(f"  ERROR converting {image_path.name}: {exc}")
            failed += 1

    print(f"Done! {converted} converted, {failed} failed.")


if __name__ == "__main__":
    main()
