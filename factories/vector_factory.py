from abc import ABC, abstractmethod
from typing import List
import pinecone
import chromadb
from config.settings import settings

class BaseVectorStore(ABC):
    @abstractmethod
    async def store_embeddings(self, texts: List[str], embeddings: List[List[float]]) -> None:
        pass
    
    @abstractmethod
    async def search(self, query_embedding: List[float], top_k: int = 5) -> List[dict]:
        pass

class PineconeStore(BaseVectorStore):
    def __init__(self):
        pinecone.init(
            api_key=settings.PINECONE_API_KEY,
            environment=settings.PINECONE_ENV
        )
        self.index = pinecone.Index(settings.PINECONE_INDEX)
    
    async def store_embeddings(self, texts: List[str], embeddings: List[List[float]]) -> None:
        vectors = [(str(i), emb, {"text": text}) for i, (emb, text) in enumerate(zip(embeddings, texts))]
        await self.index.upsert(vectors=vectors)
    
    async def search(self, query_embedding: List[float], top_k: int = 5) -> List[dict]:
        results = await self.index.query(
            vector=query_embedding,
            top_k=top_k,
            include_metadata=True
        )
        return [{"text": match.metadata["text"], "score": match.score} for match in results.matches]

class ChromaStore(BaseVectorStore):
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.create_collection(
            name="pricing_embeddings",
            metadata={"hnsw:space": "cosine"}
        )
    
    async def store_embeddings(self, texts: List[str], embeddings: List[List[float]]) -> None:
        ids = [str(i) for i in range(len(texts))]
        await self.collection.add(
            embeddings=embeddings,
            documents=texts,
            ids=ids
        )
    
    async def search(self, query_embedding: List[float], top_k: int = 5) -> List[dict]:
        results = await self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )
        return [{"text": doc, "score": score} for doc, score in zip(results.documents[0], results.distances[0])]