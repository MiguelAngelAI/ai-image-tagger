# AI Image Tagger

AI Image Tagger is a **computer vision application** that uses the **CLIP (OpenAI)** model to automatically generate descriptive tags for images.  
It includes a **FastAPI backend** for inference, a **Streamlit dashboard** for visualization, and a **SQLite database** for local persistence.  
The entire system is containerized with **Docker** for easy deployment and reproducibility.

---

## Overview

Upload an image, and the model predicts the most relevant labels with confidence scores.  
The dashboard also maintains a searchable history of recent predictions.

---

## Architecture

[Streamlit UI] → [FastAPI /predict] → [CLIP Model] → [SQLite]
        ↑                    |
        └────── /history <────┘

- `/predict` receives an uploaded image and returns predicted labels and scores.  
- `/history` retrieves recent predictions from the SQLite database.

---

## Tech Stack

| Component | Technology |
|------------|-------------|
| Backend | FastAPI, PyTorch, CLIP |
| Frontend | Streamlit, Plotly, Pandas |
| Model | CLIP ViT-B/32 (OpenAI, local inference) |
| Database | SQLite |
| Containers | Docker & Docker Compose |
| Language | Python 3.10 |

---

## Project Structure

ai-image-tagger/
├── api/                 # FastAPI backend
│   ├── main.py          # API endpoints (/predict, /history)
│   └── database.py      # SQLite persistence
│
├── app/                 # Streamlit dashboard
│   └── app.py           # Frontend UI
│
├── model/               # Model integration (CLIP)
│   └── tagger.py        # Model loading and inference
│
├── docker/
│   ├── Dockerfile.api   # Backend image
│   ├── Dockerfile.app   # Frontend image
│   └── docker-compose.yml
│
├── requirements.txt
└── README.md

---

## Local Setup

### 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate    # on Linux/Mac
.\.venv\Scripts\activate     # on Windows

### 2. Install dependencies
pip install -r requirements.txt

### 3. Run the backend
uvicorn api.main:app --reload

### 4. Run the frontend
streamlit run app/app.py

### 5. Access in the browser
- Streamlit UI → http://127.0.0.1:8501  
- API Docs (FastAPI) → http://127.0.0.1:8000/docs

---

## Run with Docker

### Build and start services
cd docker
docker compose up --build

### Stop services
docker compose down

### Exposed ports
| Service | URL |
|----------|-----|
| Backend (FastAPI) | http://127.0.0.1:8000 |
| Frontend (Streamlit) | http://127.0.0.1:8501 |

> The Streamlit app automatically connects to the backend through `BACKEND_URL=http://api:8000` inside the Docker network.

---

## Data Persistence

Predictions are saved in a local SQLite database (`predictions.db`) with the following fields:
- `filename`
- `labels`
- `scores`
- `created_at`

The database file is excluded from version control via `.gitignore`.

---

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Health check |
| `POST` | `/predict` | Accepts an image and returns labels + scores |
| `GET` | `/history?limit=10` | Retrieves recent predictions |

---

## Model Details

**Model:** CLIP ViT-B/32  
**Source:** [OpenAI CLIP (2021)](https://openai.com/research/clip)  
**Framework:** PyTorch  
**License:** MIT  
**Inference:** Runs locally, no API key required.

---

## Future Improvements

- Text-based search (“find images similar to *a cat on a sofa*”)
- Export predictions to CSV or Markdown
- Deploy on Streamlit Cloud or Hugging Face Spaces
- Analytics for most frequent predicted tags

---

## Author

**Miguel Ángel Monturiol Castillo**  
AI & ML Engineer — Computer Vision · NLP · Data Systems  
San Francisco de Heredia, Costa Rica  
[GitHub](https://github.com/miguelangelai) · [LinkedIn](https://www.linkedin.com/in/miguel-angel-monturiol-castillo)

---

## Version History

| Version | Date | Status | Notes |
|----------|------|--------|-------|
| v1.0.0 | Nov 6, 2025 | ✅ Stable | First public release (CLIP + FastAPI + Streamlit + SQLite + Docker) |
