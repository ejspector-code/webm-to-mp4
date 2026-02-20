# 🎬 WebM to MP4

A tiny Python file watcher that auto-converts `.webm` files to `.mp4` using FFmpeg. Drop files into the folder and they convert automatically.

## How It Works

1. Run `watch.py` — it monitors its own directory every 2 seconds
2. Any `.webm` file it finds gets converted to `.mp4` (H.264 + AAC)
3. A `.converted` marker prevents re-processing

## Usage

```bash
# Start the watcher
python3 watch.py

# It will print:
# 👀 Watching: /path/to/folder
# Drop .webm files here. Press Ctrl+C to stop.
```

Then just move or save `.webm` files into the same folder. They'll be converted in place.

## Requirements

- Python 3
- [FFmpeg](https://ffmpeg.org/) — install via `brew install ffmpeg` (macOS) or `sudo apt install ffmpeg` (Linux)

## Encoding Settings

| Setting   | Value                |
|-----------|----------------------|
| Video     | H.264 (`libx264`)    |
| CRF       | 23 (visually lossless) |
| Preset    | medium               |
| Audio     | AAC @ 192 kbps       |
| Faststart | ✅ (streaming-ready)  |

## License

MIT
