import streamlit as st
import pandas as pd
import plotly.express as px

from emotion_detector import EmotionDetector
from utils import EmotionUtils

st.set_page_config(
    page_title="AI Emotion Analysis Studio",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 AI Emotion Analysis Studio")

st.markdown(
    """
Analyze emotions from text using Artificial Intelligence.
"""
)

if "history" not in st.session_state:
    st.session_state.history = []

detector = EmotionDetector()

text = st.text_area(
    "Enter your text",
    height=180,
    placeholder="Type something here..."
)

analyze = st.button(
    "🔍 Analyze Emotion",
    use_container_width=True
)

if analyze:

    if text.strip():

        with st.spinner("Analyzing emotion..."):

            emotions = detector.detect_emotion(text)

        top_emotion = emotions[0]["emotion"]
        top_score = emotions[0]["score"]

        EmotionUtils.show_result(
            top_emotion,
            top_score
        )

        EmotionUtils.download_report(
            top_emotion,
            top_score
        )

        st.subheader("📊 Emotion Confidence")

        df = pd.DataFrame(emotions)

        chart = px.bar(
            df,
            x="emotion",
            y="score",
            text="score",
            color="emotion"
        )

        chart.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        chart.update_layout(
            xaxis_title="Emotion",
            yaxis_title="Confidence (%)",
            height=450,
            showlegend=False
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

        st.session_state.history.append(
            {
                "Text": text,
                "Emotion": top_emotion.title(),
                "Confidence": f"{top_score:.2f}%"
            }
        )

    else:

        st.warning("Please enter some text.")

if st.session_state.history:

    st.divider()

    st.subheader("📝 Session History")

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    if st.button("🗑 Clear History"):

        st.session_state.history = []

        st.rerun()

st.divider()

st.markdown(
"""
### 💡 Try these examples

- I am very excited about my internship.
- I feel lonely and upset today.
- I am angry because my work was rejected.
- I am scared about tomorrow's interview.
- I love spending time with my family.
- Wow! That was completely unexpected!
"""
)