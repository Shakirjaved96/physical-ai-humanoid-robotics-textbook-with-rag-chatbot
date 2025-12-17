import os
from openai import OpenAI
from qdrant_client import models
from .qdrant_client import get_qdrant_client
from .embedding_service import generate_embedding, get_embedding_dimension

# Initialize the OpenAI client
# IMPORTANT: Ensure the OPENAI_API_KEY environment variable is set.
# Example: export OPENAI_API_KEY='your_api_key_here'
openai_api_key = os.environ.get("OPENAI_API_KEY")
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY environment variable not set.")
openai_client = OpenAI(api_key=openai_api_key)

qdrant_client = get_qdrant_client()

COLLECTION_NAME = "physical_ai_robotics_essentials"

def setup_qdrant():
    """
    Creates the Qdrant collection if it doesn't exist.
    """
    try:
        qdrant_client.get_collection(collection_name=COLLECTION_NAME)
    except Exception:
        vector_size = get_embedding_dimension() # Get vector size dynamically
        qdrant_client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE),
        )

def search_documents(query: str, top_k: int = 3):
    """
    Searches for relevant documents in Qdrant.
    """
    vector = generate_embedding(query)
    search_result = qdrant_client.search(
        collection_name=COLLECTION_NAME,
        query_vector=vector,
        limit=top_k,
    )
    return [hit.payload["text"] for hit in search_result]

def generate_response(query: str, context: list[str]):
    """
    Generates a response using the OpenAI API.
    """
    context_str = "\n".join([f"- {doc}" for doc in context]) if context else "No specific context was found."

    prompt = (
        f"You are a helpful assistant that answers questions based on the provided context. "
        f"If the answer cannot be found in the context, truthfully state that you don't know or that the information is not available in the provided context. "
        f"Keep your answers concise and to the point.\n\n"
        f"Context:\n{context_str}\n\n"
        f"Question: {query}\n"
        f"Answer:"
    )

    response = openai_client.chat.completions.create(
        model="gpt-3.5-turbo",  # You can choose a different model here
        messages=[
            {"role": "system", "content": "You are a helpful assistant that answers questions based on the provided context."},
            {"role": "user", "content": prompt},
        ]
    )
    return response.choices[0].message.content

def rag_pipeline(query: str):
    """
    Orchestrates the RAG pipeline.
    """
    context = search_documents(query)
    response = generate_response(query, context)
    return response

def chunk_text(text: str, chunk_size: int = 500, chunk_overlap: int = 50) -> list[str]:
    """
    Splits a given text into smaller, overlapping chunks.
    A simple character-based chunking strategy.
    """
    if chunk_size <= chunk_overlap:
        raise ValueError("chunk_size must be greater than chunk_overlap")

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        if end >= len(text):
            break
        start += (chunk_size - chunk_overlap)
    return chunks
