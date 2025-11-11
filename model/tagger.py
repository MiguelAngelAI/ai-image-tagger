import torch
import clip
from PIL import Image
import io

# Cargar modelo CLIP (automáticamente descarga los pesos la primera vez)
device = "cuda" if torch.cuda.is_available() else "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)

# Lista base de etiquetas comunes
CANDIDATE_LABELS = [
    "person", "car", "dog", "cat", "keyboard", "computer", "tree", "phone",
    "bicycle", "building", "food", "book", "animal", "sky", "street", "beach",
    "chair", "table", "flower", "mountain", "water", "bird", "road"
]

def predict_tags(image_bytes, top_k: int = 5):
    """Genera etiquetas usando CLIP."""
    # Cargar imagen desde bytes
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    image_input = preprocess(image).unsqueeze(0).to(device)

    # Preparar etiquetas como texto
    text_inputs = torch.cat([clip.tokenize(f"a photo of a {label}") for label in CANDIDATE_LABELS]).to(device)

    # Inferencia
    with torch.no_grad():
        image_features = model.encode_image(image_input)
        text_features = model.encode_text(text_inputs)
        logits_per_image = (image_features @ text_features.T).softmax(dim=-1)

    # Obtener las etiquetas más probables
    probs = logits_per_image[0].cpu().numpy()
    top_indices = probs.argsort()[-top_k:][::-1]
    top_labels = [CANDIDATE_LABELS[i] for i in top_indices]
    top_scores = [float(probs[i]) for i in top_indices]

    return {"labels": top_labels, "scores": top_scores}
