#!/usr/bin/env python3

import subprocess
import sys
from pathlib import Path

def run_yt_dlp(url, output_name):
    command = [
        "yt-dlp",
        "--no-playlist",
        "--concurrent-fragments", "16",
        "-f", "bv*+ba/b",
        "--merge-output-format", "mp4",
        "--postprocessor-args", "ffmpeg:-movflags +faststart",
        "-o", output_name,
        url
    ]
    
    print(f"Downloading: {url}")
    print(f"Output: {output_name}")
    print("Running:", " ".join(command))
    print("-" * 60)
    
    result = subprocess.run(command)
    if result.returncode == 0:
        print(f"Success: {output_name}")
    else:
        print(f"Failed: {url}")
    print("=" * 60)
    return result.returncode == 0

def main(input_file):
    input_path = Path(input_file)
    if not input_path.exists():
        print(f"Error: File '{input_file}' not found.")
        return

    with input_path.open('r', encoding='utf-8') as f:
        lines = f.readlines()

    for line in lines:
        line = line.strip()
        if not line or ',' not in line:
            continue

        try:
            index_str, url = line.split(',', 1)
            index = index_str.strip()
            url = url.strip().strip('<>').strip('"\'')  # Clean URL
            if not url:
                continue

            # Create output filename like video_1.mp4
            output_name = f"video_{index}.mp4"
            run_yt_dlp(url, output_name)

        except Exception as e:
            print(f"Error processing line: {line}\n{e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python download_videos.py <input_file.txt>")
        sys.exit(1)
    
    main(sys.argv[1])
