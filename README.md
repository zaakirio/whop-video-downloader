# Whop Video Downloader

A Python script to batch download videos from Whop/Mux streaming URLs using yt-dlp.

## Description

This tool downloads videos from Mux streaming URLs (commonly used by Whop) in batch. It reads a list of URLs from a text file and downloads them sequentially with optimized settings for speed and quality.

## Prerequisites

Before using this script, you need to have the following installed:

- Python 3.6 or higher
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [ffmpeg](https://ffmpeg.org/)

### Installation

#### Install yt-dlp

```bash
# Using pip
pip install yt-dlp

# Or using homebrew (macOS)
brew install yt-dlp
```

#### Install ffmpeg

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

## Usage

### 1. Prepare your URL list

Create a text file (e.g., `urls.txt`) with the following format:

```
1,https://stream.mux.com/VIDEO_ID.m3u8?token=YOUR_TOKEN
2,https://stream.mux.com/VIDEO_ID.m3u8?token=YOUR_TOKEN
3,https://stream.mux.com/VIDEO_ID.m3u8?token=YOUR_TOKEN
```

Each line should contain:
- An index number (used for naming the output file)
- A comma
- The video URL

### 2. Run the script

```bash
python download_videos.py urls.txt
```

### 3. Output

Videos will be saved in the current directory with the naming format:
- `video_1.mp4`
- `video_2.mp4`
- `video_3.mp4`
- etc.

## Download Options

The script uses the following yt-dlp options:

- `--no-playlist`: Downloads only single videos (not playlists)
- `--concurrent-fragments 16`: Downloads 16 fragments simultaneously for faster speeds
- `-f bv*+ba/b`: Selects best video + best audio, or best combined format
- `--merge-output-format mp4`: Ensures output is in MP4 format
- `--postprocessor-args ffmpeg:-movflags +faststart`: Optimizes MP4 for streaming

## Troubleshooting

### yt-dlp not found
Make sure yt-dlp is installed and in your PATH:
```bash
yt-dlp --version
```

### ffmpeg not found
Ensure ffmpeg is installed:
```bash
ffmpeg -version
```

### Download fails
- Check that the URL is valid and not expired
- Verify you have a stable internet connection
- Some tokens may have expiration times