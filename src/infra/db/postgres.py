from tortoise import Tortoise
from src.utils.settings import config

class PostgresDB:
    _instance: "PostgresDB" | None = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "_initialized") and self._initialized:
            return
        self.database_url = (
            f"postgres://{config.POSTGRES_USER}:"
            f"{config.POSTGRES_PASSWORD}@"
            f"{config.POSTGRES_HOST}:{config.POSTGRES_PORT}/"
            f"{config.POSTGRES_DB}"
        )
        self.tortoise_config = {
            "connections": {"default": self.database_url},
            "apps": {
                "models": {
                    "models": ["src.api.models.models"],
                    "default_connection": "default",
                }
            },
        }
        self._initialized = True

    async def init(self):
        await Tortoise.init(config=self.tortoise_config)
        await Tortoise.generate_schemas()
        print(f"[PG] Connected to {self.database_url}")

    async def close(self):
        await Tortoise.close_connections()
        print("[PG] Connections closed")


db = PostgresDB()
