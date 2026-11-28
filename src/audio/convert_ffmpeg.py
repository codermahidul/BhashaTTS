from pathlib import Path
import subprocess

input_dir = Path("data/raw_recordings")
output_dir = Path("data/wavs_24k")
output_dir.mkdir(parents=True, exist_ok=True)

for i in range(1, 101):
    src_file = input_dir / f"Standard recording {i}.mp3"
    out_file = output_dir / f"clip_{i:04d}.wav"

    if not src_file.exists():
        print(f"Missing: {src_file}")
        continue

    cmd = [
        "ffmpeg",
        "-y",
        "-loglevel",
        "error",
        "-i",
        str(src_file),
        "-ar",
        "24000",
        "-ac",
        "1",
        "-c:a",
        "pcm_s16le",
        str(out_file),
    ]
    subprocess.run(cmd, check=True)
    print(f"Converted: {src_file.name} -> {out_file.name}")