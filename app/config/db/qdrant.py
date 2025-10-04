import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.http import models

load_dotenv()


class QdrantCollections:
    DEFAULT = os.getenv("QDRANT_COLLECTION", "default_collection")
    # Add more collections as needed


QDRANT_HOST = os.getenv("QDRANT_HOST")
QDRANT_PORT = int(os.getenv("QDRANT_PORT"))

client = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)


def create_collection():
    client.recreate_collection(
        collection_name=QdrantCollections.DEFAULT,
        vectors_config=models.VectorParams(size=768, distance=models.Distance.COSINE),
    )
