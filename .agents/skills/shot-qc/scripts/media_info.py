#!/usr/bin/env python3
"""Minimal ffprobe metadata reader for shot-qc."""
import json
import subprocess

def media_info(path):
    raw = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,width,height", "-of", "json", path], text=True)
    data = json.loads(raw)
    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), {})
    return {"video_duration": float(data.get("format", {}).get("duration", 0)),
            "width": int(video.get("width", 0) or 0), "height": int(video.get("height", 0) or 0),
            "has_audio": any(s.get("codec_type") == "audio" for s in streams)}
