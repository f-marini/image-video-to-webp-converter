# webp-convert

Two small, independent command-line tools for batch-converting media to [WebP](https://developers.google.com/speed/webp):

- **[image_to_webp.py](image_to_webp.py)** — converts images (PNG, JPEG, BMP, TIFF, GIF) to static WebP.
- **[video_to_webp.py](video_to_webp.py)** — converts videos (MP4, MOV, AVI, MKV, WEBM) to animated WebP.

Each tool reads from an input folder, writes converted files to a `webp/` subfolder, and leaves your originals untouched.

## Requirements

- Python 3.8+
- [Pillow](https://pypi.org/project/Pillow/) (for image conversion)
- [ffmpeg](https://ffmpeg.org/download.html) available on your `PATH` (for video conversion only)

Install the Python dependency:

```bash
pip install -r requirements.txt
```

Verify ffmpeg is installed (needed only for `video_to_webp.py`):

```bash
ffmpeg -version
```

## Usage

### Convert images

```bash
python image_to_webp.py [input_folder] [options]
```

By default, `input_folder` is `images/` and output goes to `images/webp/`.

| Option | Description | Default |
|---|---|---|
| `-o`, `--output` | Output folder | `<input>/webp` |
| `-q`, `--quality` | WebP quality (0-100) | `90` |
| `--lossless` | Use lossless compression instead of `--quality` | off |
| `-r`, `--recursive` | Also convert images in subfolders | off |

Examples:

```bash
# Convert everything in ./images to ./images/webp
python image_to_webp.py

# Convert a specific folder at higher quality
python image_to_webp.py photos --quality 95

# Lossless conversion, including subfolders
python image_to_webp.py photos --lossless --recursive
```

### Convert videos

```bash
python video_to_webp.py [input_folder] [options]
```

By default, `input_folder` is `videos/` and output goes to `videos/webp/`.

| Option | Description | Default |
|---|---|---|
| `-o`, `--output` | Output folder | `<input>/webp` |
| `-q`, `--quality` | WebP quality (0-100) | `75` |
| `--fps` | Output frame rate | `15` |
| `--loop` | Loop count, `0` = infinite | `0` |
| `-r`, `--recursive` | Also convert videos in subfolders | off |

Examples:

```bash
# Convert everything in ./videos to ./videos/webp
python video_to_webp.py

# Convert a specific folder at a lower frame rate for smaller files
python video_to_webp.py clips --fps 10 --quality 60
```

## Project structure

```
webp-convert/
├── image_to_webp.py   # image → WebP converter
├── video_to_webp.py   # video → WebP converter
├── images/            # put source images here (default input)
├── videos/            # put source videos here (default input)
├── requirements.txt
└── LICENSE
```

## License

Released under the [MIT License](LICENSE) — free to use, modify, and distribute.
