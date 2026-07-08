#!/usr/bin/env python3
import argparse
import json
import shutil
import subprocess
from pathlib import Path


def run(cmd):
    print("+", " ".join(str(c) for c in cmd))
    subprocess.check_call([str(c) for c in cmd])


def capture(cmd):
    return subprocess.check_output([str(c) for c in cmd], text=True)


def require(cmd):
    if not shutil.which(cmd):
        raise SystemExit(f"Ferramenta obrigatoria nao encontrada no PATH: {cmd}")


def ffprobe_video(path):
    raw = capture([
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=codec_name,pix_fmt,width,height,r_frame_rate",
        "-of",
        "json",
        path,
    ])
    data = json.loads(raw)
    return data["streams"][0]


def transcode(src, dst, codec):
    if codec == "h265":
        video_args = ["-c:v", "libx265", "-tag:v", "hvc1", "-crf", "22"]
    else:
        video_args = ["-c:v", "libx264", "-crf", "18"]
    run([
        "ffmpeg",
        "-hide_banner",
        "-y",
        "-i",
        src,
        "-map",
        "0:v:0",
        "-map",
        "0:a:0?",
        "-vf",
        "scale=1920:1080:flags=lanczos,setsar=1,fps=30",
        *video_args,
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-ar",
        "48000",
        "-ac",
        "2",
        "-movflags",
        "+faststart",
        dst,
    ])


def main():
    parser = argparse.ArgumentParser(description="Baixa video e gera midia editavel H.264/H.265.")
    parser.add_argument("url")
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--codec", choices=["h264", "h265"], default="h264")
    args = parser.parse_args()

    require("yt-dlp")
    require("ffmpeg")
    require("ffprobe")

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    original = out_dir / "video_original.%(ext)s"

    run([
        "yt-dlp",
        "-f",
        "bv*+ba/b",
        "--merge-output-format",
        "mp4",
        "--write-info-json",
        "-o",
        str(original),
        args.url,
    ])

    candidates = sorted(out_dir.glob("video_original.*"))
    media = next((p for p in candidates if p.suffix.lower() in {".mp4", ".mkv", ".webm", ".mov"}), None)
    if not media:
        raise SystemExit("Nao encontrei o video baixado.")

    info = ffprobe_video(str(media))
    print("Codec baixado:", info)

    final_name = f"video_editavel_{args.codec}.mp4"
    final_path = out_dir / final_name

    wanted = "hevc" if args.codec == "h265" else "h264"
    if info.get("codec_name") == wanted and info.get("pix_fmt") == "yuv420p":
        if media != final_path:
            shutil.copy2(media, final_path)
    else:
        transcode(str(media), str(final_path), args.codec)

    final_info = ffprobe_video(str(final_path))
    print("Arquivo editavel:", final_path)
    print("Codec final:", final_info)


if __name__ == "__main__":
    main()

