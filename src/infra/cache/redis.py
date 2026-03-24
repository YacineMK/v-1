import redis
import json
import threading
from src.utils.settings import config

class RedisBus:
    _instance: "RedisBus" | None = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, host=None, port=None, db=None):
        if hasattr(self, "_initialized") and self._initialized:
            return
        self.host = host or config.REDIS_HOST
        self.port = port or config.REDIS_PORT
        self.db = db or config.REDIS_DB
        self.client: redis.Redis | None = None
        self.pubsub: redis.client.PubSub | None = None
        self._initialized = True

    def connect(self):
        if self.client:
            return
        self.client = redis.Redis(
            host=self.host,
            port=self.port,
            db=self.db,
            decode_responses=True
        )
        self.pubsub = self.client.pubsub()
        print(f"[REDIS] Connected to {self.host}:{self.port}/{self.db}")

    def publish(self, channel: str, message: dict):
        if not self.client:
            raise RuntimeError("Redis not connected")
        self.client.publish(channel, json.dumps(message))
        print(f"[REDIS] Published to {channel}: {message}")

    def _listen(self, channel: str, handler):
        if not self.pubsub:
            raise RuntimeError("Redis not connected")
        self.pubsub.subscribe(channel)
        print(f"[REDIS] Subscribed to {channel}")
        for msg in self.pubsub.listen():
            if msg["type"] == "message":
                try:
                    data = json.loads(msg["data"])
                    handler(data)
                except Exception as e:
                    print(f"[REDIS ERROR] {e}")

    def start_worker(self, channel: str, handler):
        thread = threading.Thread(
            target=self._listen,
            args=(channel, handler),
            daemon=True
        )
        thread.start()
        print(f"[REDIS] Worker started for {channel}")


redis_bus = RedisBus()
redis_bus.connect()