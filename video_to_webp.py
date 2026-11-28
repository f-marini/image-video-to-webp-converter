#!/usr/bin/env python3
"""Convert videos (MP4, MOV, AVI, MKV, WEBM) to animated WebP using ffmpeg."""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

SUPPORTED_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv", ".webm"}


def parse_args():
    parser = argparse.ArgumentParser(description="Batch convert videos to animated WebP.")
    parser.add_argument(
        "input", nargs="?", default="videos",
        help="Folder containing videos to convert (default: videos)",
    )
    parser.add_argument(
        "-o", "--output", default=None,
        help="Folder to save WebP files to (default: <input>/webp)",
    )
    parser.add_argument(
        "-q", "--quality", type=int, default=75,
        help="WebP quality, 0-100 (default: 75)",
    )
    parser.add_argument(
        "--fps", type=int, default=15,
        help="Output frame rate (default: 15)",
    )
    parser.add_argument(
        "--loop", type=int, default=0,
        help="Number of times to loop, 0 = infinite (default: 0)",
    )
    parser.add_argument(
        "-r", "--recursive", action="store_true",
        help="Also convert videos in subfolders",
    )
    return parser.parse_args()


def find_videos(input_folder: Path, recursive: bool):
    glob = input_folder.rglob if recursive else input_folder.glob
    for path in sorted(glob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            yield path


def main():
    args = parse_args()

    if shutil.which("ffmpeg") is None:
        print("ERROR: ffmpeg was not found on your PATH. Install it from https://ffmpeg.org/download.html")
        sys.exit(1)

    input_folder = Path(args.input)
    if not input_folder.is_dir():
        print(f"ERROR: input folder '{input_folder}' does not exist.")
        sys.exit(1)

    output_folder = Path(args.output) if args.output else input_folder / "webp"
    output_folder.mkdir(parents=True, exist_ok=True)

    videos = list(find_videos(input_folder, args.recursive))
    if not videos:
        print(f"No supported videos found in '{input_folder}'.")
        return

    print(f"Converting {len(videos)} video(s) from '{input_folder}' to WebP...")

    converted, failed = 0, 0
    for video_file in videos:
        output_file = output_folder / f"{video_file.stem}.webp"
        command = [
            "ffmpeg", "-y",
            "-i", str(video_file),
            "-vf", f"fps={args.fps}",
            "-c:v", "libwebp",
            "-quality", str(args.quality),
            "-loop", str(args.loop),
            str(output_file),
        ]

        print(f"  Converting: {video_file.name}")
        try:
            subprocess.run(command, check=True, capture_output=True)
            print(f"  Done: {output_file.name}")
            converted += 1
        except subprocess.CalledProcessError as exc:
            print(f"  ERROR converting {video_file.name}: {exc.stderr.decode(errors='replace').strip()[-500:]}")
            failed += 1

    print(f"Done! {converted} converted, {failed} failed.")


if __name__ == "__main__":
    main()
