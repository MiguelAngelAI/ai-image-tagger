import os
import streamlit as st
import requests
from PIL import Image
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(page_title="AI Image Tagger", page_icon="🖼️", layout="centered")

st.title("🖼️ AI Image Tagger")
st.caption("Powered by OpenAI CLIP · Built with FastAPI + Streamlit + SQLite")

# ← nuevo: leer BACKEND_URL del entorno (para Docker) o usar localhost por defecto
DEFAULT_API_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")
API_URL = st.sidebar.text_input("Backend API URL", DEFAULT_API_URL)

st.sidebar.markdown("---")
menu = st.sidebar.radio("Navigation", ["🏠 Predict", "📊 History"])

# --- PREDICT TAB ---
if menu == "🏠 Predict":
    uploaded_file = st.file_uploader("📤 Upload an image", type=["jpg", "jpeg", "png"])

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)

        if st.button("🔍 Predict"):
            mime_type = uploaded_file.type or "image/png"
            files = {"image": (uploaded_file.name, uploaded_file.getvalue(), mime_type)}

            try:
                resp = requests.post(f"{API_URL}/predict", files=files, timeout=60)
                if resp.ok:
                    result = resp.json()
                    st.success("✅ Prediction successful!")

                    labels = result["labels"]
                    scores = result["scores"]

                    st.subheader("📋 Predicted Tags")
                    for label, score in zip(labels, scores):
                        st.write(f"**{label.capitalize()}** — {score*100:.1f}%")

                    # Plotly bar chart
                    fig = go.Figure(
                        data=[go.Bar(
                            x=labels[::-1],
                            y=[s * 100 for s in scores[::-1]],
                            orientation='v',
                            marker=dict(color="skyblue")
                        )]
                    )
                    fig.update_layout(
                        title="Prediction Confidence (%)",
                        xaxis_title="Label",
                        yaxis_title="Confidence",
                        template="plotly_white",
                        height=400
                    )
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.error(f"API error ({resp.status_code}): {resp.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error: {e}")

# --- HISTORY TAB ---
elif menu == "📊 History":
    st.subheader("📜 Recent Predictions")

    if st.button("🔄 Refresh history"):
        pass  # just triggers rerun

    try:
        response = requests.get(f"{API_URL}/history?limit=15", timeout=10)
        if response.ok:
            data = response.json()["predictions"]
            if not data:
                st.info("No predictions saved yet.")
            else:
                # Transform into DataFrame
                records = []
                for p in data:
                    records.append({
                        "Filename": p["filename"],
                        "Labels": ", ".join(p["labels"]),
                        "Created at": p["created_at"].split("T")[0] + " " + p["created_at"].split("T")[1][:5]
                    })
                df = pd.DataFrame(records)
                st.dataframe(df, use_container_width=True)
        else:
            st.error(f"API error ({response.status_code})")
    except Exception as e:
        st.error(f"Failed to fetch history: {e}")
