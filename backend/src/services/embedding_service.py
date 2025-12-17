import os
from sentence_transformers import SentenceTransformer

EMBEDDING_MODEL_NAME = os.environ.get("EMBEDDING_MODEL_NAME", "all-MiniLM-L6-v2")

# Initialize the sentence-transformer model.
model = SentenceTransformer(EMBEDDING_MODEL_NAME)

def get_embedding_model():
    """
    Returns the sentence-transformer model instance.
    """
    return model

def generate_embedding(text: str):
    """
    Generates an embedding for the given text.
    """
    return model.encode(text)

def generate_embeddings(texts: list[str]):
    """
    Generates embeddings for a list of texts.
    """
    return model.encode(texts)

def get_embedding_dimension():
    """
    Returns the dimension of the embedding vectors.
    """
    return model.get_sentence_embedding_dimension()
