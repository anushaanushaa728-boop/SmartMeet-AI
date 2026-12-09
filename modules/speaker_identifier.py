
def identify_speakers(meeting_data):
    """Group transcript sentences by speaker."""

    speakers = {}

    for segment in meeting_data["segments"]:
        speaker_id = segment["speaker_id"]

        if speaker_id not in speakers:
            speakers[speaker_id] = []

        speakers[speaker_id].append({
            "segment_id": segment["segment_id"],
            "text": segment["text"],
            "start": segment["start"],
            "end": segment["end"]
        })

    return speakers
