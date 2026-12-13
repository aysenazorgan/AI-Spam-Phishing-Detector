# AI Spam & Phishing Detector

An educational Python application that combines machine learning, natural language processing, and rule-based analysis to flag potentially suspicious English messages.

## Features

- Three-class text classification: legitimate, spam, or phishing.
- TF-IDF text features and logistic regression.
- Rule-based indicators for urgency, sensitive information requests, links, and other patterns.
- Interactive Streamlit interface with model scores and a heuristic risk score.
- Automated unit and integration smoke tests.

## Getting started

Use Python 3.10 or later. From the repository directory, run:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Enter an English message and select **Analyze Message**. The app does not open or visit links in submitted text.

## Run tests

```bash
python -m unittest -v test_detector
```

## Project structure

| File | Purpose |
| --- | --- |
| `dataset.csv` | Small, synthetic labeled training dataset |
| `text_processor.py` | Text normalization |
| `classifier.py` | TF-IDF and logistic regression pipeline |
| `risk_analyzer.py` | Rule-based risk indicators |
| `app.py` | Streamlit interface |
| `test_detector.py` | Automated tests |
| `requirements.txt` | Python dependencies |

## Limitations

The model is trained on only 30 synthetic examples (10 per class). Some phishing examples describe suspicious messages rather than represent realistic emails. No independent evaluation or calibration has been established. Model confidence is the largest predicted class probability, not a verified probability of safety. The risk score is a heuristic, not a probability; ordinary links and legitimate requests may trigger warnings, and dangerous messages may be missed. The model is intended for English text only.

This is a learning prototype, not a production security tool. Never rely on it to decide whether to open links or share credentials. Avoid entering sensitive or confidential information. Future work includes representative public datasets, held-out evaluation, and improved indicator analysis.

## License

MIT (see `LICENSE`).
