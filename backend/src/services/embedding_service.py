from sentence_transformers import SentenceTransformer

# Initialize the sentence-transformer model.
# "all-MiniLM-L6-v2" is a good and lightweight model.
model = SentenceTransformer('all-MiniLM-L6-v2')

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
