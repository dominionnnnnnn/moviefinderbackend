import whisper

model = whisper.load_model("tiny")

def transcribe(audio_path):
    text = model.transcribe(audio_path)["text"]
    print(f"Transcribed Text: {text}")
    return text
