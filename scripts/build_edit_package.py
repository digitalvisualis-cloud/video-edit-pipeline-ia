#!/usr/bin/env python3
import argparse
import html
import json
import shutil
import subprocess
from pathlib import Path
from urllib.parse import quote

import yaml


def run(cmd):
    print("+", " ".join(str(c) for c in cmd))
    subprocess.check_call([str(c) for c in cmd])


def capture(cmd):
    return subprocess.check_output([str(c) for c in cmd], text=True)


def require(cmd):
    if not shutil.which(cmd):
        raise SystemExit(f"Ferramenta obrigatoria nao encontrada no PATH: {cmd}")


def seconds(tc):
    h, m, s = tc.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def frames(sec, fps):
    return round(float(sec) * fps)


def qpath(path):
    return "file://" + quote(str(Path(path).resolve()), safe="/:")


def slug(text):
    allowed = []
    for ch in text.lower():
        if ch.isalnum():
            allowed.append(ch)
        elif ch in {"-", "_", " "}:
            allowed.append("_")
    out = "".join(allowed).strip("_")
    while "__" in out:
        out = out.replace("__", "_")
    return out or "clip"


def ffprobe_format(path):
    raw = capture(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path])
    return json.loads(raw)["format"]


def ffprobe_video(path):
    raw = capture([
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=codec_name,pix_fmt,width,height",
        "-of",
        "json",
        path,
    ])
    return json.loads(raw)["streams"][0]


def render_reference(source, cuts, out_path, work_dir, fps, width, height):
    work_dir.mkdir(parents=True, exist_ok=True)
    concat = work_dir / "concat_list.txt"
    concat.write_text("", encoding="utf-8")
    for idx, cut in enumerate(cuts, start=1):
        file_path = work_dir / f"{idx:02d}_{slug(cut['name'])}.mp4"
        run([
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-ss",
            cut["start"],
            "-to",
            cut["end"],
            "-i",
            source,
            "-map",
            "0:v:0",
            "-map",
            "0:a:0?",
            "-vf",
            f"scale={width}:{height}:flags=lanczos,setsar=1,fps={fps}",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "18",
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
            file_path,
        ])
        with concat.open("a", encoding="utf-8") as f:
            f.write(f"file '{file_path.resolve()}'\n")
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", concat, "-c", "copy", "-movflags", "+faststart", out_path])


def make_finalcut_xml(source, cuts, out_path, timeline_name, fps, width, height):
    source_duration = float(ffprobe_format(source)["duration"])
    source_frames = frames(source_duration, fps)
    cursor = 0
    clips = []
    for cut in cuts:
        src_in = frames(seconds(cut["start"]), fps)
        src_out = frames(seconds(cut["end"]), fps)
        dur = max(1, src_out - src_in)
        clips.append((cut["name"], cursor, src_in, dur))
        cursor += dur
    spine = "\n".join(
        f'        <asset-clip name="{html.escape(name)}" ref="r2" offset="{offset}/{fps}s" start="{src_in}/{fps}s" duration="{dur}/{fps}s" tcFormat="NDF" audioRole="dialogue"/>'
        for name, offset, src_in, dur in clips
    )
    xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE fcpxml>
<fcpxml version="1.11">
  <resources>
    <format id="r1" name="FFVideoFormat1080p{fps}" frameDuration="1/{fps}s" width="{width}" height="{height}" colorSpace="1-1-1 (Rec. 709)"/>
    <asset id="r2" name="{html.escape(Path(source).stem)}" start="0s" duration="{source_frames}/{fps}s" hasVideo="1" format="r1" hasAudio="1" audioSources="1" audioChannels="2" audioRate="48000">
      <media-rep kind="original-media" src="{qpath(source)}"/>
    </asset>
  </resources>
  <library>
    <event name="Video Pipeline">
      <project name="{html.escape(timeline_name)}">
        <sequence format="r1" duration="{cursor}/{fps}s" tcStart="0s" tcFormat="NDF" audioLayout="stereo" audioRate="48k">
          <spine>
{spine}
          </spine>
        </sequence>
      </project>
    </event>
  </library>
</fcpxml>
'''
    out_path.write_text(xml, encoding="utf-8")


def build_premiere_media(source, cuts, media_dir, fps, width, height, handle_seconds):
    media_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for idx, cut in enumerate(cuts, start=1):
        start = seconds(cut["start"])
        end = seconds(cut["end"])
        handle_start = max(0, start - handle_seconds)
        handle_end = end + handle_seconds
        handle_in = start - handle_start
        edit_dur = end - start
        handle_dur = handle_end - handle_start
        filename = f"{idx:02d}_{slug(cut['name'])}_H264.mp4"
        out = media_dir / filename
        run([
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-ss",
            f"{handle_start:.3f}",
            "-t",
            f"{handle_dur:.3f}",
            "-i",
            source,
            "-map",
            "0:v:0",
            "-map",
            "0:a:0?",
            "-vf",
            f"scale={width}:{height}:flags=lanczos,setsar=1,fps={fps}",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "18",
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
            out,
        ])
        rows.append({
            "idx": idx,
            "name": cut["name"],
            "file": out,
            "in": frames(handle_in, fps),
            "dur": frames(edit_dur, fps),
            "file_dur": frames(float(ffprobe_format(str(out))["duration"]), fps),
        })
    return rows


def build_original_source_rows(source, cuts, fps):
    source_path = Path(source).resolve()
    source_duration = float(ffprobe_format(str(source_path))["duration"])
    file_duration = frames(source_duration, fps)
    rows = []
    for idx, cut in enumerate(cuts, start=1):
        source_in = frames(seconds(cut["start"]), fps)
        source_out = frames(seconds(cut["end"]), fps)
        rows.append({
            "idx": idx,
            "name": cut["name"],
            "file": source_path,
            "in": source_in,
            "dur": max(1, source_out - source_in),
            "file_dur": file_duration,
        })
    return rows


def make_premiere_xml(rows, out_path, timeline_name, fps, width, height):
    cursor = 0
    for row in rows:
        row["start"] = cursor
        row["end"] = cursor + row["dur"]
        row["out"] = row["in"] + row["dur"]
        cursor = row["end"]

    def file_xml(row, fid):
        media = row["file"]
        return f'''<file id="{fid}">
  <name>{html.escape(media.name)}</name>
  <pathurl>{qpath(media)}</pathurl>
  <rate><timebase>{fps}</timebase><ntsc>FALSE</ntsc></rate>
  <duration>{row['file_dur']}</duration>
  <media>
    <video><samplecharacteristics><rate><timebase>{fps}</timebase><ntsc>FALSE</ntsc></rate><width>{width}</width><height>{height}</height><anamorphic>FALSE</anamorphic><pixelaspectratio>square</pixelaspectratio><fielddominance>none</fielddominance></samplecharacteristics></video>
    <audio><samplecharacteristics><depth>16</depth><samplerate>48000</samplerate></samplecharacteristics><channelcount>2</channelcount></audio>
  </media>
</file>'''

    video_items = []
    audio1_items = []
    audio2_items = []
    for row in rows:
        idx = row["idx"]
        fid = f"file-{idx}"
        vid = f"clipitem-v{idx}"
        a1 = f"clipitem-a1-{idx}"
        a2 = f"clipitem-a2-{idx}"
        name = html.escape(row["name"])
        rate = f"<rate><timebase>{fps}</timebase><ntsc>FALSE</ntsc></rate>"
        video_items.append(f'''        <clipitem id="{vid}">
          <name>{name}</name><duration>{row['dur']}</duration>{rate}
          <start>{row['start']}</start><end>{row['end']}</end><in>{row['in']}</in><out>{row['out']}</out>
          {file_xml(row, fid)}
          <link><linkclipref>{vid}</linkclipref><mediatype>video</mediatype><trackindex>1</trackindex><clipindex>{idx}</clipindex></link>
          <link><linkclipref>{a1}</linkclipref><mediatype>audio</mediatype><trackindex>1</trackindex><clipindex>{idx}</clipindex><groupindex>1</groupindex></link>
          <link><linkclipref>{a2}</linkclipref><mediatype>audio</mediatype><trackindex>2</trackindex><clipindex>{idx}</clipindex><groupindex>1</groupindex></link>
        </clipitem>''')
        for track, aid, bucket in [(1, a1, audio1_items), (2, a2, audio2_items)]:
            bucket.append(f'''        <clipitem id="{aid}">
          <name>{name}</name><duration>{row['dur']}</duration>{rate}
          <start>{row['start']}</start><end>{row['end']}</end><in>{row['in']}</in><out>{row['out']}</out>
          <file id="{fid}"/>
          <sourcetrack><mediatype>audio</mediatype><trackindex>{track}</trackindex></sourcetrack>
          <link><linkclipref>{vid}</linkclipref><mediatype>video</mediatype><trackindex>1</trackindex><clipindex>{idx}</clipindex></link>
          <link><linkclipref>{a1}</linkclipref><mediatype>audio</mediatype><trackindex>1</trackindex><clipindex>{idx}</clipindex><groupindex>1</groupindex></link>
          <link><linkclipref>{a2}</linkclipref><mediatype>audio</mediatype><trackindex>2</trackindex><clipindex>{idx}</clipindex><groupindex>1</groupindex></link>
        </clipitem>''')

    xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE xmeml>
<xmeml version="4">
  <sequence id="sequence-1">
    <name>{html.escape(timeline_name)}</name>
    <duration>{cursor}</duration>
    <rate><timebase>{fps}</timebase><ntsc>FALSE</ntsc></rate>
    <media>
      <video>
        <format><samplecharacteristics><rate><timebase>{fps}</timebase><ntsc>FALSE</ntsc></rate><width>{width}</width><height>{height}</height><anamorphic>FALSE</anamorphic><pixelaspectratio>square</pixelaspectratio><fielddominance>none</fielddominance></samplecharacteristics></format>
        <track>
{chr(10).join(video_items)}
        </track>
      </video>
      <audio>
        <format><samplecharacteristics><depth>16</depth><samplerate>48000</samplerate></samplecharacteristics></format>
        <track>
{chr(10).join(audio1_items)}
        </track>
        <track>
{chr(10).join(audio2_items)}
        </track>
      </audio>
    </media>
  </sequence>
</xmeml>
'''
    out_path.write_text(xml, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Gera pacote editavel Final Cut + Premiere.")
    parser.add_argument("--source", required=True)
    parser.add_argument("--cuts", required=True)
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()

    require("ffmpeg")
    require("ffprobe")

    source = str(Path(args.source).resolve())
    with open(args.cuts, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    fps = int(config.get("fps", 30))
    width = int(config.get("width", 1920))
    height = int(config.get("height", 1080))
    handle_seconds = float(config.get("handle_seconds", 3))
    timeline_name = config.get("timeline_name", "Timeline_Editavel")
    cuts = config["cuts"]

    out_dir = Path(args.out_dir)
    media_dir = out_dir / "media"
    xml_dir = out_dir / "xml"
    ref_dir = out_dir / "referencia"
    docs_dir = out_dir / "docs"
    work_dir = out_dir / "_work"
    for d in [media_dir, xml_dir, ref_dir, docs_dir]:
        d.mkdir(parents=True, exist_ok=True)

    codec = ffprobe_video(source)
    (docs_dir / "source_codec.json").write_text(json.dumps(codec, indent=2), encoding="utf-8")

    reference = ref_dir / "referencia_render.mp4"
    render_reference(source, cuts, str(reference), work_dir, fps, width, height)

    make_finalcut_xml(source, cuts, xml_dir / "FinalCut_IMPORTAR.fcpxml", timeline_name, fps, width, height)
    rows = build_original_source_rows(source, cuts, fps)
    make_premiere_xml(rows, xml_dir / "Premiere_IMPORTAR_ORIGINAL_TIMECODES.xml", timeline_name, fps, width, height)

    cuts_text = "\n".join(f"{c['name']}: {c['start']} -> {c['end']} | {c.get('reason', '')}" for c in cuts)
    (docs_dir / "MAPA_CORTES.txt").write_text(cuts_text + "\n", encoding="utf-8")
    (out_dir / "LEIA-ME.md").write_text(f"""# Pacote Editavel

Timeline: {timeline_name}

## Final Cut Pro

Importe:

`xml/FinalCut_IMPORTAR.fcpxml`

## Premiere Pro

Importe:

`xml/Premiere_IMPORTAR_ORIGINAL_TIMECODES.xml`

Se pedir relink, aponte para o video completo original usado como fonte.

Os cortes da timeline usam os timecodes `in/out` desse arquivo completo.

## Referencia

Compare com:

`referencia/referencia_render.mp4`

## Codec Da Fonte

Veja:

`docs/source_codec.json`
""", encoding="utf-8")

    print("Pacote gerado:", out_dir)
    print("Final Cut:", xml_dir / "FinalCut_IMPORTAR.fcpxml")
    print("Premiere:", xml_dir / "Premiere_IMPORTAR_ORIGINAL_TIMECODES.xml")
    print("Referencia:", reference)


if __name__ == "__main__":
    main()
