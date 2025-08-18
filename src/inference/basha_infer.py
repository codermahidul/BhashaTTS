import os
from TTS.api import TTS


# Bengali male voice model
tts = TTS(model_name="tts_models/bn/bengali/vits-male", progress_bar=True, gpu=False)

# Save output to examples folder
output_path = "examples/bengali.wav"
tts.tts_to_file(text="আমি বাংলায় কথা বলি।", file_path=output_path)

print(f"Audio generated at: {output_path}")