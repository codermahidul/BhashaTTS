from pathlib import Path

wav_dir = Path("data/wavs_24k")
script_path = Path("data/scripts/session_01.txt")

wav_files = sorted(wav_dir.glob("clip_*.wav"))
lines = [
    line.strip().strip('"')
    for line in script_path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

print(f"WAV count   : {len(wav_files)}")
print(f"Script lines: {len(lines)}")

assert len(wav_files) == len(lines) == 100, (
    f"Mismatch! Found {len(wav_files)} WAVs and {len(lines)} lines."
)
print("OK: Exact 100-to-100 match.")