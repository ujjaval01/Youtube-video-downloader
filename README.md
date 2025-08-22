# Local Video Downloader (Educational)

This app is for **local, educational use**. Use it only for content you own or that is explicitly public domain / open-licensed. Do **not** deploy publicly or use it to bypass any site's Terms of Service.

## 1) Prerequisites
- **Python 3.9+** installed
- **FFmpeg** installed and available in PATH
  - Windows: download FFmpeg, unzip, and add the `bin` folder to PATH
  - macOS: `brew install ffmpeg`
  - Ubuntu/Debian: `sudo apt update && sudo apt install ffmpeg`

## 2) Setup
```bash
cd video_downloader_flask

# (optional) create venv
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate

# install deps
pip install -r requirements.txt
