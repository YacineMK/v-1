import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
import asyncio
from dotenv import load_dotenv
load_dotenv()
if not os.getenv("GOOGLE_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_KEY", "")

from tortoise import Tortoise
from infra.cache.redis import connect_redis, get_redis
from infra.db.postgres import TORTOISE_CONFIG
from src.workflow import product_workflow
from src.agents.reporter import agent as reporter_agent
from api.models.models import Message

async def process_and_save(data):
    await Tortoise.init(config=TORTOISE_CONFIG)
    try:
        channel_id = data.get("channel_id")
        input_data = data.get("data", {})
        
        print(f"Starting workflow for channel {channel_id}...")
        workflow_response = product_workflow.run(input=json.dumps(input_data))
        
        print("Generating report...")
        report = reporter_agent.run(str(workflow_response.content))
        
        print("Saving report to DB...")
        await Message.create(channel_id=int(channel_id), message=report.content, is_system=True)
        print("Done.")
    except Exception as e:
        print(f"Error processing task: {e}")
    finally:
        await Tortoise.close_connections()

def sync_handler(data):
    print(f"Received task data: {data}")
    asyncio.run(process_and_save(data))

if __name__ == "__main__":
    print("Worker starting...")
    connect_redis()
    redis_bus = get_redis()
    print("Worker listening on task_channel...")
    redis_bus.subscribe("task_channel", sync_handler)
