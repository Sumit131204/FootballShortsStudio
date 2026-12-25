"""Extract FFprobe specs, 1fps frames, scene cuts, audio stats, and contact sheets."""

import json
import math
import re
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = ROOT / "research" / "reference-analysis"

REFS = [
    ("reference-01", ROOT / "references" / "videos" / "reference-01.mp4"),
    ("reference-02", ROOT / "references" / "videos" / "reference-02.mp4"),
]


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def make_contact_sheet(
    images: list[tuple[str, Path]], out_path: Path, cols: int = 5, thumb_w: int = 216, thumb_h: int = 384
) -> None:
    if not images:
        return
    rows = math.ceil(len(images) / cols)
    pad = 12
    label_h = 28
    canvas_w = cols * (thumb_w + pad) + pad
    canvas_h = rows * (thumb_h + label_h + pad) + pad
    sheet = Image.new("RGB", (canvas_w, canvas_h), (20, 22, 26))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for idx, (label, img_path) in enumerate(images):
        r, c = divmod(idx, cols)
        x = pad + c * (thumb_w + pad)
        y = pad + r * (thumb_h + label_h + pad)
        with Image.open(img_path) as im:
            im_resized = im.convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(im_resized, (x, y))
        draw.rectangle([x, y + thumb_h, x + thumb_w, y + thumb_h + label_h], fill=(35, 38, 46))
        draw.text((x + 6, y + thumb_h + 7), label, fill=(240, 240, 240), font=font)

    sheet.save(out_path, optimize=True)


def analyze_ref(ref_name: str, video_path: Path) -> dict:
    ref_dir = OUT_ROOT / ref_name
    frames_1fps = ref_dir / "frames_1fps"
    scenes_dir = ref_dir / "scene_changes"
    frames_1fps.mkdir(parents=True, exist_ok=True)
    scenes_dir.mkdir(parents=True, exist_ok=True)

    # 1. FFprobe streams & format
    probe_raw = run([
        "ffprobe", "-v", "error", "-count_frames",
        "-show_entries", "format=duration,size,bit_rate:stream=index,codec_type,codec_name,width,height,display_aspect_ratio,r_frame_rate,avg_frame_rate,nb_read_frames,sample_rate,channels,channel_layout,bit_rate",
        "-of", "json", str(video_path),
    ]).stdout
    probe = json.loads(probe_raw)

    # 2. Extract 1fps frames (plus frame at t=0.1s so first frame is crisp)
    for old in frames_1fps.glob("*.png"):
        old.unlink()
    run([
        "ffmpeg", "-y", "-i", str(video_path),
        "-vf", "fps=1",
        str(frames_1fps / "sec_%03d.png"),
    ])
    one_fps_list = sorted(frames_1fps.glob("sec_*.png"))
    labeled_1fps = [(f"{i:02d}s ({p.stem})", p) for i, p in enumerate(one_fps_list)]
    make_contact_sheet(labeled_1fps, ref_dir / "contact_sheet_1fps.png", cols=6)

    # 3. Detect scene changes (threshold 0.22) and extract timestamps
    for old in scenes_dir.glob("*.png"):
        old.unlink()
    sc_proc = subprocess.run([
        "ffmpeg", "-y", "-i", str(video_path),
        "-vf", "select=eq(n\\,0)+gt(scene\\,0.20),showinfo",
        "-vsync", "vfr",
        str(scenes_dir / "cut_%03d.png"),
    ], capture_output=True, text=True)
    pts_times = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", sc_proc.stderr)]
    cut_files = sorted(scenes_dir.glob("cut_*.png"))
    cuts = []
    labeled_cuts = []
    for idx, p in enumerate(cut_files):
        ts = pts_times[idx] if idx < len(pts_times) else None
        label = f"#{idx+1} t={ts:.2f}s" if ts is not None else f"#{idx+1}"
        cuts.append({"index": idx + 1, "timestamp_sec": ts, "file": p.name})
        labeled_cuts.append((label, p))
    make_contact_sheet(labeled_cuts, ref_dir / "contact_sheet_scenes.png", cols=6)

    # 4. Audio volumedetect & silencedetect
    vol_proc = subprocess.run([
        "ffmpeg", "-i", str(video_path),
        "-af", "volumedetect,silencedetect=noise=-35dB:d=0.2",
        "-f", "null", "-",
    ], capture_output=True, text=True)
    mean_vol = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", vol_proc.stderr)
    max_vol = re.search(r"max_volume:\s*([-\d.]+)\s*dB", vol_proc.stderr)
    silences = []
    starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", vol_proc.stderr)]
    ends_durs = re.findall(r"silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)", vol_proc.stderr)
    for i, (e, d) in enumerate(ends_durs):
        s = starts[i] if i < len(starts) else None
        silences.append({"start_sec": s, "end_sec": float(e), "duration_sec": float(d)})

    metrics = {
        "reference": ref_name,
        "video_path": str(video_path.relative_to(ROOT)),
        "ffprobe": probe,
        "one_fps_frame_count": len(one_fps_list),
        "scene_cuts_threshold_0_22": cuts,
        "scene_cut_count": len(cuts),
        "audio_analysis": {
            "mean_volume_db": float(mean_vol.group(1)) if mean_vol else None,
            "max_volume_db": float(max_vol.group(1)) if max_vol else None,
            "silence_intervals_below_minus35db_ge_0_2s": silences,
        },
    }
    (ref_dir / "measured_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    return metrics


def main() -> None:
    all_metrics = {}
    for name, path in REFS:
        m = analyze_ref(name, path)
        all_metrics[name] = {
            "duration": m["ffprobe"]["format"]["duration"],
            "1fps_frames": m["one_fps_frame_count"],
            "scene_cuts": m["scene_cut_count"],
            "mean_db": m["audio_analysis"]["mean_volume_db"],
            "max_db": m["audio_analysis"]["max_volume_db"],
            "silences": len(m["audio_analysis"]["silence_intervals_below_minus35db_ge_0_2s"]),
        }
    print(json.dumps(all_metrics, indent=2))


if __name__ == "__main__":
    main()
