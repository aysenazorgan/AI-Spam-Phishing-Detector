import streamlit as st

from classifier import MessageClassifier
from risk_analyzer import analyze_risk


st.set_page_config(
    page_title="AI Spam & Phishing Detector",
    page_icon="🛡️"
)

st.title("AI Spam & Phishing Detector")
st.write("Analyze suspicious messages using AI and NLP.")


@st.cache_resource
def load_classifier():
    classifier = MessageClassifier()
    classifier.train()
    return classifier


message = st.text_area(
    "Enter an email or message",
    height=200
)

if st.button("Analyze Message"):

    if not message.strip():
        st.warning("Please enter a message.")

    else:
        classifier = load_classifier()

        prediction = classifier.predict(message)
        risk = analyze_risk(message)

        st.subheader("AI Classification")

        st.metric(
            "Predicted Category",
            prediction["label"].title()
        )

        st.metric(
            "Model Confidence",
            f"{prediction['confidence']:.1%}"
        )

        st.subheader("Security Analysis")

        st.metric("Risk Score", f"{risk['risk_score']}/100")
        st.progress(risk["risk_score"] / 100)

        if risk["risk_level"] == "High":
            st.error("High risk indicators detected.")
        elif risk["risk_level"] == "Medium":
            st.warning("Potentially suspicious message.")
        else:
            st.info("Few risk indicators detected.")

        st.subheader("Detected Indicators")

        for indicator in risk["indicators"]:
            st.write(f"- {indicator}")

        if not risk["indicators"]:
            st.write("No rule-based indicators detected.")

st.divider()

st.caption(
    "Educational AI prototype. Results are not "
    "a guarantee of message safety. "
    "Do not enter confidential information."
)
