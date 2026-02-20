#!/usr/bin/env python3
"""
Drop .webm files into this folder and they'll auto-convert to .mp4.
Checks for new files every 2 seconds.
"""

import subprocess
import sys
import time
from pathlib import Path

WATCH_DIR = Path(__file__).parent
DONE_MARKER = ".converted"


def convert(webm_file):
    mp4_file = webm_file.with_suffix(".mp4")
    marker = webm_file.with_suffix(DONE_MARKER)

    if mp4_file.exists() or marker.exists():
        return

    print(f"🎬 Converting: {webm_file.name}")
    try:
        subprocess.run(
            [
                "ffmpeg", "-i", str(webm_file),
                "-c:v", "libx264", "-crf", "23", "-preset", "medium",
                "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", "-y",
                str(mp4_file),
            ],
            check=True,
            capture_output=True,
        )
        marker.touch()
        print(f"✅ Done: {mp4_file.name}")
    except FileNotFoundError:
        print("❌ FFmpeg not installed! Run: brew install ffmpeg / sudo apt install ffmpeg")
        sys.exit(1)
    except subprocess.CalledProcessError:
        print(f"❌ Failed: {webm_file.name}")


if __name__ == "__main__":
    print(f"👀 Watching: {WATCH_DIR}")
    print("Drop .webm files here. Press Ctrl+C to stop.\n")

    try:
        while True:
            for f in sorted(WATCH_DIR.glob("*.webm")):
                convert(f)
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nStopped.")