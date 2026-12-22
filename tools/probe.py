"""Inspect a trusted local media file without transcoding it."""
import argparse
import shutil
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("file", type=Path)
file = parser.parse_args().file
if not file.is_file():
    parser.error("Expected a local file")
if not shutil.which("ffprobe"):
    parser.error("Requires ffprobe, included with FFmpeg")
try:
    raise SystemExit(subprocess.call([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-of", "json",
        "-show_entries", "format=duration,size,format_name:stream=index,codec_type,"
        "codec_name,width,height,avg_frame_rate,pix_fmt,color_space,color_transfer,"
        "color_primaries,sample_rate,channels:stream_side_data=rotation",
        str(file.resolve())], timeout=30))
except subprocess.TimeoutExpired:
    parser.error("Media inspection exceeded 30 seconds")
