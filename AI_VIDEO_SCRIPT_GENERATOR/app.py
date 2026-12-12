
import streamlit as st
import random
import pandas as pd

st.set_page_config(page_title="AI Video Script Generator", page_icon="🎬", layout="wide")

# Platform settings
PLATFORMS = {
    "YouTube": 150,
    "Instagram Reel": 160,
    "TikTok": 160,
    "YouTube Short": 150,
    "Explainer": 150,
    "Promotional": 150
}

def generate_script(topic, platform, tone, duration):
    hooks = [
        f"Have you ever wondered about {topic}?",
        f"Want to learn something amazing about {topic}?",
        f"Stop scrolling! Here is everything you need to know about {topic}.",
        f"By the end of this video, you will understand {topic}."
    ]

    intro = (
        f"Welcome! Today we are exploring {topic}. "
        f"In this video, I will explain the important concepts "
        f"and share useful tips in a simple way."
    )

    main = (
        f"Let's understand {topic} step by step.\n\n"
        f"1. Introduction: Understand the basic concepts of {topic}.\n\n"
        f"2. Important Points: Learn the key features and benefits of {topic}.\n\n"
        f"3. Practical Applications: Explore how {topic} is used in real life.\n\n"
        f"4. Tips: Practise regularly and keep improving your knowledge."
    )

    cta = (
        "If you enjoyed this video, please like, share and subscribe. "
        "Comment below and tell us what you think. Thank you for watching!"
    )

    hook = random.choice(hooks)

    sections = {
        "Hook": hook,
        "Introduction": intro,
        "Main Content": main,
        "Call To Action": cta
    }

    words = sum(len(text.split()) for text in sections.values())
    wpm = PLATFORMS[platform]
    estimated_seconds = words / wpm * 60

    broll = [
        f"Show an opening title related to {topic}.",
        "Display relevant stock footage.",
        "Show screen recordings or demonstrations.",
        "Use animated text to highlight important points.",
        "Display charts, images and examples."
    ]

    titles = [
        f"The Complete Guide to {topic.title()}",
        f"Learn {topic.title()} Easily",
        f"Top Tips About {topic.title()}",
        f"Everything You Need to Know About {topic.title()}"
    ]

    return sections, words, estimated_seconds, broll, titles


st.title("🎬 AI VIDEO SCRIPT GENERATOR")
st.write("Generate video scripts for different social media platforms.")

st.divider()

# Input section
st.subheader("📝 Enter Video Details")

col1, col2 = st.columns(2)

with col1:
    topic = st.text_input("Enter Video Topic", placeholder="Example: Artificial Intelligence")
    platform = st.selectbox("Select Platform", list(PLATFORMS.keys()))

with col2:
    tone = st.selectbox(
        "Select Video Tone",
        ["Informative", "Funny", "Professional", "Educational", "Engaging"]
    )
    duration = st.slider("Target Duration (minutes)", 1, 10, 3)

if st.button("✨ Generate Video Script", type="primary"):
    if not topic.strip():
        st.warning("Please enter a video topic.")
    else:
        sections, words, seconds, broll, titles = generate_script(
            topic, platform, tone, duration
        )

        st.session_state["sections"] = sections
        st.session_state["words"] = words
        st.session_state["seconds"] = seconds
        st.session_state["broll"] = broll
        st.session_state["titles"] = titles
        st.session_state["topic"] = topic
        st.session_state["platform"] = platform

# Results
if "sections" in st.session_state:

    st.divider()
    st.subheader("📊 Script Performance")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Words", st.session_state["words"])
    c2.metric("Estimated Time", f"{int(st.session_state['seconds']//60)} min {int(st.session_state['seconds']%60)} sec")
    c3.metric("Platform", st.session_state["platform"])

    st.subheader("📄 Generated Video Script")

    for heading, content in st.session_state["sections"].items():
        with st.expander(heading, expanded=True):
            st.write(content)

    st.subheader("🎥 B-Roll Suggestions")
    for item in st.session_state["broll"]:
        st.write("•", item)

    st.subheader("📌 Video Title Suggestions")
    for item in st.session_state["titles"]:
        st.write("•", item)

    # Download script
    script_text = f"VIDEO SCRIPT: {st.session_state['topic']}\n\n"
    for heading, content in st.session_state["sections"].items():
        script_text += f"\n{heading}\n{content}\n"

    script_text += "\nB-ROLL SUGGESTIONS\n"
    script_text += "\n".join(st.session_state["broll"])

    script_text += "\n\nTITLE SUGGESTIONS\n"
    script_text += "\n".join(st.session_state["titles"])

    st.download_button(
        "⬇️ Download Video Script",
        script_text,
        file_name="video_script.txt"
    )

    st.success("Your video script has been generated successfully!")

st.divider()
st.caption("AI Video Script Generator | Python and Streamlit")
