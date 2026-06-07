import time
from app.core.config import get_settings
from app.services.redis_client import redis_client

settings = get_settings()

class RateLimiter:
    def allow(self, client_id: str, route: str, limit: int | None = None) -> bool:
        limit = limit or settings.rate_limit_default_per_minute
        window = int(time.time() // 60)
        key = f"rl:{client_id}:{route}:{window}"
        count = redis_client.incr(key)
        if count == 1:
            redis_client.expire(key, 65)
        return int(count) <= limit

rate_limiter = RateLimiter()
