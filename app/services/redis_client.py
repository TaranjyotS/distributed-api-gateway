import json
import time
from typing import Any

from redis import Redis
from redis.exceptions import RedisError

from app.core.config import get_settings


class MemoryRedis:
    def __init__(self):
        self.store: dict[str, tuple[str, float | None]] = {}

    def get(self, key: str):
        item = self.store.get(key)
        if not item:
            return None
        value, expires = item
        if expires and expires < time.time():
            self.store.pop(key, None)
            return None
        return value

    def setex(self, key: str, ttl: int, value: str):
        self.store[key] = (value, time.time() + ttl)

    def incr(self, key: str):
        current = self.get(key)
        value = int(current or 0) + 1
        self.store[key] = (str(value), self.store.get(key, (None, None))[1])
        return value

    def expire(self, key: str, ttl: int):
        if key in self.store:
            self.store[key] = (self.store[key][0], time.time() + ttl)

    def delete(self, key: str):
        self.store.pop(key, None)


def get_redis():
    settings = get_settings()
    try:
        client = Redis.from_url(
            settings.redis_url,
            decode_responses=True,
            socket_connect_timeout=0.2,
        )
        client.ping()
        return client
    except RedisError:
        return MemoryRedis()


redis_client = get_redis()


def cache_get(key: str) -> Any | None:
    raw = redis_client.get(key)
    return json.loads(raw) if raw else None


def cache_set(key: str, value: Any, ttl: int) -> None:
    redis_client.setex(key, ttl, json.dumps(value))
