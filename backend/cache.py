import time
from typing import Optional

# In-memory cache with TTL support
cache_store = {}


def get_cached(key: str) -> Optional[str]:
    """Get value from cache, return None if expired or not found"""
    if key in cache_store:
        value, expiry = cache_store[key]
        if time.time() < expiry:
            return value
        else:
            # Expired, delete it
            del cache_store[key]
            return None
    return None


def set_cache(key: str, value: str, ttl: int = 15):
    """Store value in cache with TTL in seconds"""
    expiry = time.time() + ttl
    cache_store[key] = (value, expiry)


def delete_cache(key: str):
    """Delete a key from cache"""
    if key in cache_store:
        del cache_store[key]