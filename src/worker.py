import asyncio
import json
from utils.settings import config
from infra.cache.redis import redis_bus
from infra.db.postgres import db, get_db
from workflow import product_workflow
from infra.db.models.models import Message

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

        session = db.get_session()
        try:
            msg = Message(
                channel_id=int(channel_id),
                message=json.dumps(workflow_response),
                is_system=1
            )
            session.add(msg)
            session.commit()
        finally:
            session.close()

        print(f"[SUCCESS] Channel {channel_id} processed")

    except Exception as e:
        print(f"[ERROR] Channel {channel_id}: {e}")


def sync_handler(data: dict):
    print(f"[TASK RECEIVED] {data}")
    asyncio.run(process_and_save(data))


def main():
    print("[BOOT] Worker starting...")

    try:
        asyncio.run(db.init())
        print("[DB] PostgreSQL connected")
    except Exception as e:
        print(f"[DB WARNING] Could not connect to PostgreSQL: {e}")

    redis_bus.start_worker("task_channel", sync_handler)

    print("[LISTENING] task_channel")
    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("[SHUTDOWN] Closing DB connections...")
        try:
            asyncio.run(db.close())
        except Exception:
            pass


if __name__ == "__main__":
    main()