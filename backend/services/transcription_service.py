import whisper
import os

# Global model variable
whisper_model = None


# Load Whisper Model
def load_whisper_model(model_size="base"):

    global whisper_model

    if whisper_model is None:

        print("Loading Whisper AI Model...")

        whisper_model = whisper.load_model(model_size)

        print("Whisper Model Loaded Successfully!")

    return whisper_model


# Transcribe Audio
def transcribe_audio(audio_path):

    if not os.path.exists(audio_path):

        raise FileNotFoundError(
            f"Audio file not found: {audio_path}"
        )

    model = load_whisper_model()

    print("Starting Audio Transcription...")

    result = model.transcribe(
        audio_path,
        fp16=False
    )

    transcript = result["text"].strip()

    print("Transcription Completed Successfully!")

    return transcript


# Detect Language
def detect_audio_language(audio_path):

    model = load_whisper_model()

    audio = whisper.load_audio(audio_path)

    audio = whisper.pad_or_trim(audio)

    mel = whisper.log_mel_spectrogram(
        audio,
        n_mels=model.dims.n_mels
    ).to(model.device)

    _, probabilities = model.detect_language(mel)

    detected_language = max(
        probabilities,
        key=probabilities.get
    )

    return detected_language