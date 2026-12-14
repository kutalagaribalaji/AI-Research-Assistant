
import numpy as np
from sentence_transformers import SentenceTransformer


# Pre-trained sentence embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Load the model only when needed
_model = None


def get_embedding_model():
    global _model

    if _model is None:
        print("Loading Hugging Face embedding model...")
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def generate_embeddings(chunks):
    """
    Convert document chunks into numerical vectors.
    """

    if not chunks:
        raise ValueError("No chunks provided")

    texts = [chunk["text"] for chunk in chunks]

    model = get_embedding_model()

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    return np.asarray(embeddings, dtype=np.float32)
