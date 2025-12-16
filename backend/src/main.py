from fastapi import FastAPI
from pydantic import BaseModel
from .services.rag_service import rag_pipeline, setup_qdrant
from .services.qdrant_client import get_qdrant_client
from .services.embedding_service import generate_embedding
from qdrant_client import models

app = FastAPI()

# Call setup_qdrant on startup to ensure the collection exists.
setup_qdrant()

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    response: str

class DocumentRequest(BaseModel):
    text: str
    id: int

@app.get("/")
def read_root():
    return {"message": "Physical AI & Humanoid Robotics RAG Chatbot API"}

@app.post("/query", response_model=QueryResponse)
async def query(request: QueryRequest):
    """
    Accepts a query and returns a response from the RAG pipeline.
    """
    response = rag_pipeline(request.query)
    return QueryResponse(response=response)

@app.post("/add-document")
async def add_document(request: DocumentRequest):
    """
    A temporary endpoint to add a document to the Qdrant collection.
    """
    qdrant_client = get_qdrant_client()
    vector = generate_embedding(request.text)
    
    qdrant_client.upsert(
        collection_name="physical_ai_robotics_essentials",
        points=[
            models.PointStruct(
                id=request.id,
                vector=vector.tolist(),
                payload={"text": request.text},
            )
        ],
        wait=True,
    )
    return {"message": "Document added successfully"}
