import os
from TTS.api import TTS

tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=True, gpu=False)

text = "I am talking in Bengali."
output_path = os.path.join(os.getcwd(), "examples", "output.wav")  # Absolute path

# Make sure the directory exists
os.makedirs(os.path.dirname(output_path), exist_ok=True)

tts.tts_to_file(text=text, file_path=output_path)
print(f"Audio generated at: {output_path}")