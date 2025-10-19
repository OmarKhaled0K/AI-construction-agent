from abc import ABC, abstractmethod
from typing import Any
import redis
import memcache
from config.settings import settings

class BaseCache(ABC):
    @abstractmethod
    async def get(self, key: str) -> Any:
        pass
    
    @abstractmethod
    async def set(self, key: str, value: Any, ttl: int = None) -> None:
        pass
    
    @abstractmethod
    async def delete(self, key: str) -> None:
        pass

class RedisCache(BaseCache):
    def __init__(self):
        self.client = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            db=settings.REDIS_DB,
            decode_responses=True
        )
    
    async def get(self, key: str) -> Any:
        return self.client.get(key)
    
    async def set(self, key: str, value: Any, ttl: int = None) -> None:
        if ttl:
            self.client.setex(key, ttl, value)
        else:
            self.client.set(key, value)
    
    async def delete(self, key: str) -> None:
        self.client.delete(key)

class MemcachedCache(BaseCache):
    def __init__(self):
        self.client = memcache.Client([f"{settings.MEMCACHED_HOST}:{settings.MEMCACHED_PORT}"])
    
    async def get(self, key: str) -> Any:
        return self.client.get(key)
    
    async def set(self, key: str, value: Any, ttl: int = None) -> None:
        self.client.set(key, value, time=ttl)
    
    async def delete(self, key: str) -> None:
        self.client.delete(key)