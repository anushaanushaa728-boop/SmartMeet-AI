
from faster_whisper import WhisperModel


def transcribe_audio(audio_path):
    model = WhisperModel(
        "small",
        device="cpu",
        compute_type="int8"
    )

    segments, info = model.transcribe(
        audio_path,
        beam_size=5,
        language=None,
        vad_filter=True,
        condition_on_previous_text=False
    )

    transcript_segments = []

    for index, segment in enumerate(segments):
        text = segment.text.strip()

        if not text:
            continue

        transcript_segments.append({
            "segment_id": f"S{len(transcript_segments) + 1:03d}",
            "speaker_id": "Unknown",
            "start": segment.start,
            "end": segment.end,
            "text": text
        })

    return {
        "meeting_id": "AUDIO001",
        "segments": transcript_segments
    }
