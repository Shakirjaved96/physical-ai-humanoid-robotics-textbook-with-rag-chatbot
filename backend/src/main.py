from .services.rag_service import rag_pipeline, setup_qdrant, chunk_text
from .services.qdrant_client import get_qdrant_client
from .services.embedding_service import generate_embedding, generate_embeddings # Import generate_embeddings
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
    id: int # Original document ID, used for creating unique chunk IDs
    source: str = None # Optional source metadata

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
    Adds a document to the Qdrant collection, chunking it and adding metadata.
    """
    qdrant_client = get_qdrant_client()
    
    chunks = chunk_text(request.text)
    points = []
    for i, chunk in enumerate(chunks):
        vector = generate_embedding(chunk) # Single embedding generation still used here
        # Create a unique ID for each chunk
        chunk_id = int(hashlib.sha256(f"{request.id}-{i}-{chunk}".encode()).hexdigest(), 16) % (10**18)
        
        payload = {"text": chunk, "original_doc_id": request.id}
        if request.source:
            payload["source"] = request.source

        points.append(
            models.PointStruct(
                id=chunk_id,
                vector=vector.tolist(),
                payload=payload,
            )
        )
    
    if points:
        qdrant_client.upsert(
            collection_name="physical_ai_robotics_essentials",
            points=points,
            wait=True,
        )
    
    return {"message": f"Document '{request.id}' added successfully as {len(points)} chunks."}

class BatchDocumentRequest(BaseModel):
    documents: list[DocumentRequest]

@app.post("/add-documents-batch")
async def add_documents_batch(request: BatchDocumentRequest):
    """
    Adds multiple documents to the Qdrant collection in a batch, chunking them and adding metadata.
    """
    qdrant_client = get_qdrant_client()
    
    all_chunks_to_embed = []
    chunk_metadata = [] # Store metadata associated with each chunk for point creation
    
    for doc_req in request.documents:
        chunks = chunk_text(doc_req.text)
        for i, chunk in enumerate(chunks):
            all_chunks_to_embed.append(chunk)
            chunk_metadata.append({
                "original_doc_id": doc_req.id,
                "source": doc_req.source,
                "chunk_text": chunk,
                "chunk_index": i
            })
    
    if not all_chunks_to_embed:
        return {"message": "No documents or chunks to add."}

    # Generate embeddings in a batch
    all_embeddings = generate_embeddings(all_chunks_to_embed)
    
    points = []
    for i, embedding in enumerate(all_embeddings):
        meta = chunk_metadata[i]
        chunk_id = int(hashlib.sha256(f"{meta['original_doc_id']}-{meta['chunk_index']}-{meta['chunk_text']}".encode()).hexdigest(), 16) % (10**18)
        
        payload = {"text": meta['chunk_text'], "original_doc_id": meta['original_doc_id']}
        if meta['source']:
            payload["source"] = meta['source']

        points.append(
            models.PointStruct(
                id=chunk_id,
                vector=embedding.tolist(),
                payload=payload,
            )
        )
    
    if points:
        qdrant_client.upsert(
            collection_name="physical_ai_robotics_essentials",
            points=points,
            wait=True,
        )
    
    return {"message": f"Successfully added {len(request.documents)} documents as {len(points)} chunks."}

@app.delete("/delete-document/{original_doc_id}")
async def delete_document(original_doc_id: int):
    """
    Deletes all chunks associated with a given original document ID from the Qdrant collection.
    """
    qdrant_client = get_qdrant_client()

    delete_result = qdrant_client.delete(
        collection_name="physical_ai_robotics_essentials",
        points_selector=models.PointSelector(
            filter=models.Filter(
                must=[
                    models.FieldCondition(
                        key="original_doc_id",
                        range=models.Range(
                            gte=original_doc_id,
                            lte=original_doc_id,
                        ),
                    ),
                ],
            ),
        ),
        wait=True,
    )
    
    if delete_result.status == models.UpdateStatus.COMPLETED:
        return {"message": f"Document with original_doc_id '{original_doc_id}' and its associated chunks deleted successfully."}
    else:
        raise HTTPException(status_code=500, detail=f"Failed to delete document: {delete_result.error}")

@app.get("/list-documents")
async def list_documents():
    """
    Lists unique original document IDs and their sources from the Qdrant collection.
    """
    qdrant_client = get_qdrant_client()

    documents_info = {}
    
    # Scroll through all points in the collection
    scroll_result, _ = qdrant_client.scroll(
        collection_name="physical_ai_robotics_essentials",
        limit=1000, # Adjust limit as needed, or implement pagination
        with_payload=True,
        with_vectors=False,
    )

    for record in scroll_result:
        payload = record.payload
        original_doc_id = payload.get("original_doc_id")
        source = payload.get("source", "N/A")

        if original_doc_id is not None:
            if original_doc_id not in documents_info:
                documents_info[original_doc_id] = {
                    "id": original_doc_id,
                    "source": source,
                    "chunk_count": 0
                }
            documents_info[original_doc_id]["chunk_count"] += 1
    
    return list(documents_info.values())

