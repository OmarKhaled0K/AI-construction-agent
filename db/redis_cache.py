import redis
from config.settings import settings

def get_redis_client():
    """
    Get a Redis client instance
    """
    return redis.Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        db=settings.REDIS_DB,
        decode_responses=True
    )