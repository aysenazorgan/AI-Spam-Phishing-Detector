from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from text_processor import clean_text


class MessageClassifier:
    """Machine learning classifier for suspicious messages."""

    def __init__(self):
        self.model = Pipeline([
            ("tfidf", TfidfVectorizer(
                preprocessor=clean_text,
                ngram_range=(1, 2)
            )),
            ("classifier", LogisticRegression(
                max_iter=1000,
                random_state=42
            ))
        ])

    def train(self, dataset_path=None):
        if dataset_path is None:
            dataset_path = Path(__file__).with_name("dataset.csv")

        data = pd.read_csv(dataset_path)
        self.model.fit(data["text"], data["label"])

    def predict(self, message):
        prediction = self.model.predict([message])[0]
        probabilities = self.model.predict_proba([message])[0]

        return {
            "label": prediction,
            "confidence": float(max(probabilities)),
            "probabilities": {
                label: float(probability)
                for label, probability in zip(
                    self.model.classes_, probabilities
                )
            }
        }
