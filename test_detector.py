import unittest

from classifier import MessageClassifier
from risk_analyzer import analyze_risk
from text_processor import clean_text, preprocess_messages


class TextProcessingTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(clean_text("  HELLO, 123! "), "hello numbertoken")

    def test_url_and_email_tokens(self):
        self.assertEqual(
            clean_text("Visit https://example.com or email test@example.com"),
            "visit urltoken or email emailtoken",
        )

    def test_batch_processing(self):
        self.assertEqual(preprocess_messages(["Hello!", "WORLD"]), ["hello", "world"])


class RiskAnalysisTests(unittest.TestCase):
    def test_ordinary_message(self):
        result = analyze_risk("See you at the meeting tomorrow.")
        self.assertEqual(result["risk_score"], 0)
        self.assertEqual(result["risk_level"], "Low")

    def test_multiple_indicators(self):
        result = analyze_risk("Urgent: verify your password at https://example.com")
        self.assertEqual(result["risk_score"], 85)
        self.assertEqual(result["risk_level"], "High")
        self.assertIn("External link detected", result["indicators"])


class ClassifierTests(unittest.TestCase):
    def test_prediction_output(self):
        classifier = MessageClassifier()
        classifier.train()
        result = classifier.predict("Please review the report.")
        self.assertIn(result["label"], {"legitimate", "spam", "phishing"})
        self.assertEqual(set(result["probabilities"]), {"legitimate", "spam", "phishing"})
        self.assertAlmostEqual(sum(result["probabilities"].values()), 1.0)
        self.assertAlmostEqual(result["confidence"], max(result["probabilities"].values()))


if __name__ == "__main__":
    unittest.main()
