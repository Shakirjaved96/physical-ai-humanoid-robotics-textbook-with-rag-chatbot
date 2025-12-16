import os
from openai import OpenAI
from qdrant_client import models
from .qdrant_client import get_qdrant_client
from .embedding_service import generate_embedding

# Initialize the OpenAI client
# IMPORTANT: Replace "YOUR_API_KEY" with your actual OpenAI API key.
# You can also set the OPENAI_API_KEY environment variable.
openai_client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", "YOUR_API_KEY"))

qdrant_client = get_qdrant_client()

COLLECTION_NAME = "physical_ai_robotics_essentials"

def setup_qdrant():
    """
    Creates the Qdrant collection if it doesn't exist.
    """
    try:
        qdrant_client.get_collection(collection_name=COLLECTION_NAME)
    except Exception:
        qdrant_client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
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
    prompt = f"Answer the following question based on the provided context:\n\n"
    prompt += "Context:\n"
    for doc in context:
        prompt += f"- {doc}\n"
    prompt += f"\nQuestion: {query}\n"
    prompt += "Answer:"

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
    setup_qdrant()
    context = search_documents(query)
    response = generate_response(query, context)
    return response
