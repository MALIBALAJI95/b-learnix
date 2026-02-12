from typing import List, Any
import numpy as np
from your_vector_database_client import VectorDatabaseClient  # Replace with actual client import

class VectorStore:
    def __init__(self, db_url: str):
        self.client = VectorDatabaseClient(db_url)

    def index(self, vectors: List[np.ndarray], metadata: List[dict]) -> None:
        for vector, meta in zip(vectors, metadata):
            self.client.index(vector.tolist(), meta)

    def query(self, vector: np.ndarray, top_k: int = 5) -> List[dict]:
        results = self.client.query(vector.tolist(), top_k)
        return results

    def delete(self, vector_id: str) -> None:
        self.client.delete(vector_id)

    def update(self, vector_id: str, new_vector: np.ndarray, new_metadata: dict) -> None:
        self.client.update(vector_id, new_vector.tolist(), new_metadata)