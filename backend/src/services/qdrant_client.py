from qdrant_client import QdrantClient

# Initialize the Qdrant client.
# For local development, we can use an in-memory instance.
# For production, you might want to use a Qdrant server or Qdrant Cloud.
# client = QdrantClient(host="localhost", port=6333)
# client = QdrantClient(url="<your-qdrant-url>", api_key="<your-qdrant-api-key>")
client = QdrantClient(":memory:")

# You can also create a collection here if it doesn't exist.
# The embedding model will determine the vector size.
# We will use a sentence-transformer model which has a dimension of 384.
# client.recreate_collection(
#     collection_name="physical_ai_robotics_essentials",
#     vector_size=384,
# )

def get_qdrant_client():
    """
    Returns the Qdrant client instance.
    """
    return client
