from .database import init_db, save_prediction, get_predictions
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from model.tagger import predict_tags

app = FastAPI(title="AI Image Tagger API")

# Permitir llamadas desde Streamlit (localhost:8501 por defecto)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:8501", "http://localhost:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "AI Image Tagger API is running 🚀"}


@app.post("/predict")
async def predict(image: UploadFile = File(...)):
    valid_types = {
        "image/jpeg", "image/png", "image/jpg",
        "image/x-png", "image/x-jpg", "application/octet-stream"
    }

    if image.content_type not in valid_types:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid image type: {image.content_type}. Use JPG or PNG."
        )

    image_bytes = await image.read()
    results = predict_tags(image_bytes)

    # Guardar en la base de datos
    save_prediction(
        filename=image.filename,
        labels=results["labels"],
        scores=results["scores"]
    )

    return {"labels": results["labels"], "scores": results["scores"]}


@app.get("/history")
def history(limit: int = 10):
    """Devuelve las predicciones más recientes."""
    data = get_predictions(limit)
    return {"predictions": data}


# Inicializar DB al iniciar el servidor
init_db()
