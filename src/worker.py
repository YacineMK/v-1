import asyncio
import json
from src.utils.settings import config
from src.infra.cache.redis import redis_bus
from src.infra.db.postgres import db
from src.workflow import product_workflow
from src.api.models.models import Message

if not config.GOOGLE_API_KEY:
    raise RuntimeError("Missing GOOGLE_API_KEY")


async def process_and_save(data: dict):
    try:
        channel_id = data.get("channel_id")
        input_data = data.get("data", {})

        if not channel_id:
            raise ValueError("Missing channel_id")

        print(f"[INFO] Processing channel {channel_id}")

        workflow_response = await asyncio.to_thread(
            product_workflow.run,
            input=json.dumps(input_data)
        )


        await Message.create(
            channel_id=int(channel_id),
            message=report.content,
            is_system=True
        )

        print(f"[SUCCESS] Channel {channel_id} processed")

    except Exception as e:
        print(f"[ERROR] Channel {channel_id}: {e}")


def sync_handler(data: dict):
    print(f"[TASK RECEIVED] {data}")
    asyncio.run(process_and_save(data))


def main():
    print("[BOOT] Worker starting...")

    asyncio.run(db.init())
    redis_bus.start_worker("task_channel", sync_handler)

    print("[LISTENING] task_channel")
    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("[SHUTDOWN] Closing DB connections...")
        asyncio.run(db.close())


if __name__ == "__main__":
    main()