from transformers import pipeline


class EmotionDetector:
    def __init__(self):
        self.classifier = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            top_k=None
        )

    def detect_emotion(self, text):
        result = self.classifier(text)

        # Handle different Transformers versions
        if isinstance(result, list) and len(result) > 0:
            if isinstance(result[0], dict):
                result = result
            else:
                result = result[0]

        emotions = []

        for item in result:
            emotions.append({
                "emotion": item["label"],
                "score": round(item["score"] * 100, 2)
            })

        emotions.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return emotions