import redis
import json
import os
import threading
from dotenv import load_dotenv

load_dotenv()


class RedisPubSub:
    def __init__(self, host="localhost", port=6379, db=0):
        self.host = host
        self.port = port
        self.db = db
        self.client = None
        self.pubsub = None

    def connect(self):
        self.client = redis.Redis(
            host=self.host,
            port=self.port,
            db=self.db,
            decode_responses=True
        )
        self.pubsub = self.client.pubsub()
        print("Connected to Redis")

    def publish(self, channel, message: dict):
        if not self.client:
            raise Exception("Not connected to Redis")

        payload = json.dumps(message)
        self.client.publish(channel, payload)
        print(f"Published to {channel}: {message}")

    def subscribe(self, channel, handler):
        if not self.pubsub:
            raise Exception("Not connected to Redis")

        self.pubsub.subscribe(channel)
        print(f"Subscribed to {channel}")

        for msg in self.pubsub.listen():
            if msg["type"] == "message":
                try:
                    data = json.loads(msg["data"])
                    handler(data)
                except Exception as e:
                    print("Error processing message:", e)

    def start_worker(self, channel, handler):
        thread = threading.Thread(
            target=self.subscribe,
            args=(channel, handler),
            daemon=True
        )
        thread.start()
        print(f"Worker started for channel: {channel}")


# --------------- module-level singleton ---------------
_redis_bus: RedisPubSub | None = None


def get_redis() -> RedisPubSub:
    """Return the shared Redis instance (must call connect_redis() first)."""
    if _redis_bus is None:
        raise RuntimeError("Redis not connected. Call connect_redis() first.")
    return _redis_bus


def connect_redis():
    """Create and connect the module-level singleton."""
    global _redis_bus
    _redis_bus = RedisPubSub(
        host=os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", "6379")),
        db=int(os.getenv("REDIS_DB", "0")),
    )
    _redis_bus.connect()