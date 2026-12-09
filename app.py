
import json

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from modules.decision_extractor import (
    load_meeting_data,
    extract_decisions
)
from modules.evidence_verifier import verify_decisions
from modules.contradiction_detector import detect_contradictions
from modules.speaker_identifier import identify_speakers


# Page configuration
st.set_page_config(
    page_title="SmartMeetAI",
    page_icon="🤖",
    layout="wide"
)


# Dashboard heading
st.title("🤖 SmartMeetAI")
st.subheader("AI-Based Meeting Decision Verification")

st.write(
    "Upload a JSON meeting transcript to analyze decisions."
)


# File upload
st.header("📂 Upload Meeting File")

uploaded_file = st.file_uploader(
    "Upload JSON transcript",
    type=["json"]
)


# Analyze button
if st.button("Analyze Meeting", type="primary"):

    try:
        with st.spinner("Analyzing meeting..."):

            # Load transcript
            if uploaded_file is not None:
                meeting_data = json.load(uploaded_file)
            else:
                meeting_data = load_meeting_data()

            # Process meeting
            decisions = extract_decisions(meeting_data)

            verification = verify_decisions(
                decisions,
                meeting_data
            )

            results = detect_contradictions(verification)

            speakers = identify_speakers(meeting_data)

        st.success("Analysis completed!")

        # Meeting transcript
        st.header("📝 Meeting Transcript")

        for segment in meeting_data["segments"]:
            st.write(
                f'[{segment["start"]:.1f}s - '
                f'{segment["end"]:.1f}s] '
                f'{segment["text"]}'
            )

        # Extracted decisions
        st.header("📌 Extracted Decisions")

        if decisions:
            st.dataframe(
                pd.DataFrame(decisions),
                use_container_width=True
            )
        else:
            st.info("No decisions found.")

        # Verification results
        st.header("🔍 Verification Results")

        if results:
            st.dataframe(
                pd.DataFrame(results),
                use_container_width=True
            )
        else:
            st.info("No verification results found.")

        # Speaker information
        st.header("🎤 Speaker Information")

        for speaker, segments in speakers.items():

            with st.expander(speaker):

                for segment in segments:
                    st.write(segment["text"])

        # Meeting summary
        st.header("📊 Meeting Summary")

        verified_count = sum(
            1 for r in results
            if r["final_status"] == "Verified"
        )

        uncertain_count = sum(
            1 for r in results
            if r["final_status"] == "Uncertain"
        )

        contradicted_count = sum(
            1 for r in results
            if r["final_status"] == "Contradicted"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Decisions Found",
            len(decisions)
        )

        col2.metric(
            "Verified",
            verified_count
        )

        col3.metric(
            "Uncertain",
            uncertain_count
        )

        st.metric(
            "Contradicted",
            contradicted_count
        )

        # Decision status chart
        st.header("📈 Decision Status Chart")

        status_counts = {
            "Verified": verified_count,
            "Uncertain": uncertain_count,
            "Contradicted": contradicted_count
        }

        status_counts = {
            key: value
            for key, value in status_counts.items()
            if value > 0
        }

        if status_counts:

            fig, ax = plt.subplots()

            pd.Series(status_counts).plot(
                kind="bar",
                ax=ax
            )

            ax.set_xlabel("Decision Status")
            ax.set_ylabel("Number of Decisions")
            ax.set_title("Meeting Decision Verification")

            plt.xticks(rotation=0)
            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)

    except Exception as error:

        st.error(f"Analysis failed: {error}")
