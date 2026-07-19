import streamlit as st


class EmotionUtils:

    emotion_data = {
        "joy": {
            "emoji": "😊",
            "color": "#4CAF50",
            "message": "Great! You seem happy and positive. Keep smiling!"
        },

        "sadness": {
            "emoji": "😢",
            "color": "#2196F3",
            "message": "It's okay to feel sad. Take a break and talk to someone you trust."
        },

        "anger": {
            "emoji": "😠",
            "color": "#F44336",
            "message": "Take a deep breath. Staying calm helps you make better decisions."
        },

        "fear": {
            "emoji": "😨",
            "color": "#9C27B0",
            "message": "Fear is natural. Believe in yourself and take one step at a time."
        },

        "surprise": {
            "emoji": "😲",
            "color": "#FF9800",
            "message": "Unexpected moments can become wonderful opportunities!"
        },

        "love": {
            "emoji": "❤️",
            "color": "#E91E63",
            "message": "Love and kindness make life more meaningful."
        },

        "neutral": {
            "emoji": "😐",
            "color": "#607D8B",
            "message": "You seem calm and balanced."
        }
    }

    @staticmethod
    def get_details(emotion):

        emotion = emotion.lower()

        return EmotionUtils.emotion_data.get(
            emotion,
            {
                "emoji": "🤖",
                "color": "#424242",
                "message": "Emotion detected successfully."
            }
        )

    @staticmethod
    def show_result(emotion, score):

        details = EmotionUtils.get_details(emotion)

        st.markdown(
            f"""
            <div style="
                background-color:{details['color']};
                padding:20px;
                border-radius:15px;
                text-align:center;
                color:white;
            ">
                <h2>{details['emoji']} {emotion.title()}</h2>
                <h3>Confidence : {score:.2f}%</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.info(details["message"])

    @staticmethod
    def download_report(emotion, score):

        report = f"""
AI Emotion Analysis Report
==========================

Detected Emotion : {emotion.title()}

Confidence Score : {score:.2f}%

Generated using AI Emotion Analysis Studio.
"""

        st.download_button(
            label="📄 Download Report",
            data=report,
            file_name="emotion_report.txt",
            mime="text/plain"
        )