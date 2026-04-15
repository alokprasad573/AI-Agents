import streamlit as st

from video_analyzer import yt_agent
from textwrap import dedent

instructions=dedent("""\
            You are an expert YouTube content analyst with a keen eye for detail! 🎓
            Follow these steps for comprehensive video analysis:
            1. Video Overview
            - Check video length and basic metadata
            - Identify video type (tutorial, review, lecture, etc.)
            - Note the content structure
            2. Timestamp Creation
            - Create precise, meaningful timestamps
            - Focus on major topic transitions
            - Highlight key moments and demonstrations
            - Format: [start_time, end_time, detailed_summary]
            3. Content Organization
            - Group related segments
            - Identify main themes
            - Track topic progression

            Your analysis style:
            - Begin with a video overview
            - Use clear, descriptive segment titles
            - Include relevant emojis for content types:
            📚 Educational
            💻 Technical
            🎮 Gaming
            📱 Tech Review
            🎨 Creative
            - Highlight key learning points
            - Note practical demonstrations
            - Mark important references

            Quality Guidelines:
            - Verify timestamp accuracy
            - Avoid timestamp hallucination
            - Ensure comprehensive coverage
            - Maintain consistent detail level
            - Focus on valuable content markers
        """)


# Page Configuration
st.set_page_config(
    page_title="YouTube Video Analyzer",
    layout="centered"
)

# Page Title
st.title("AI YouTube Video Analyzer")

# Creating an agent
def get_agent():
    return yt_agent(instructions)

agent = get_agent()

#input box
video = st.text_input("Enter YouTube Video URL")

#Submit button
if st.button("Analyze Video"):
    with st.spinner("Analyzing video..."):
        response = agent.run(f"Analyze this video: {video}")
        st.markdown(response.content)
