import os
from qdrant_client import QdrantClient

# Configure Qdrant client connection via environment variables.
# QDRANT_URL: The URL of the Qdrant service (e.g., "http://localhost:6333").
# QDRANT_API_KEY: API key for Qdrant Cloud or server with API key enabled.
# If QDRANT_URL is not set, an in-memory client will be used.

QDRANT_URL = os.environ.get("QDRANT_URL")
QDRANT_API_KEY = os.environ.get("QDRANT_API_KEY")

if QDRANT_URL:
    client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
    print(f"Connecting to Qdrant at: {QDRANT_URL}")
else:
    client = QdrantClient(":memory:")
    print("Using in-memory Qdrant client.")

def get_qdrant_client():
    """
    Returns the Qdrant client instance.
    """
    return client
