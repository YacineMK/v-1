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

        print(f"[WORKER] Processing channel {channel_id}")
        print(f"[WORKER] Input data: {input_data}")

        workflow_response = product_workflow.run(input=json.dumps(input_data))

        print(f"[WORKER] Workflow completed for channel {channel_id}")
        print(f"[WORKER] Response: {workflow_response}")

        session = db.get_session()
        try:
            response_content = workflow_response.content if hasattr(workflow_response, 'content') else str(workflow_response)
            
            msg = Message(
                channel_id=int(channel_id),
                message=response_content,
                is_system=True
            )
            session.add(msg)
            session.commit()
            print(f"[WORKER] Saved to database - Message ID: {msg.id}")
        finally:
            session.close()

        print(f"[SUCCESS] Channel {channel_id} completed")

    except Exception as e:
        print(f"[ERROR] Channel {channel_id}: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()


def sync_handler(data: dict):
    print(f"[QUEUE] Task received from Redis")
    print(f"[QUEUE] Data: {data}")
    asyncio.run(process_and_save(data))


def main():
    print("[BOOT] Worker starting...")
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