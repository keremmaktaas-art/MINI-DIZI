import json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "episodes/episode-01.json").read_text(encoding="utf-8"))
assets = ROOT / "assets" / "episode-01"
out_dir = ROOT / "output"
out_dir.mkdir(exist_ok=True)
clips = []

def run(cmd):
    subprocess.run(cmd, check=True)

for i, scene in enumerate(data["scenes"], 1):
    image = assets / f"scene-{i:02d}.jpg"
    if not image.exists():
        raise SystemExit(f"Missing {image.relative_to(ROOT)}. Add one 9:16 JPG for each scene.")
    start, end = scene["time"].split("-")
    def seconds(t):
        m, s = t.split(":")
        return int(m) * 60 + int(s)
    duration = seconds(end) - seconds(start)
    clip = out_dir / f"clip-{i:02d}.mp4"
    # Slow Ken Burns movement on each still; output 1080x1920, 24 fps.
    vf = (
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,"
        f"zoompan=z='min(zoom+0.00035,1.08)':d={duration*24}:"
        "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=24,"
        "format=yuv420p"
    )
    run(["ffmpeg", "-y", "-loop", "1", "-i", str(image), "-t", str(duration),
         "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "22", str(clip)])
    clips.append(clip)

concat_file = out_dir / "clips.txt"
concat_file.write_text("".join(f"file '{p.name}'\n" for p in clips), encoding="utf-8")
final = out_dir / "kayip-mektup-bolum-01.mp4"
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
     "-c", "copy", "-movflags", "+faststart", str(final)])
print(f"Created {final}")
