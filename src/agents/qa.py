from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
from utils.settings import config
import os

load_dotenv()
from config.prompts.qa import system
from tools.tests import Tests as TestTool
from agno.models.anthropic import Claude

agent = Agent(
    name="QA Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.1,
        top_p=0.95,
        top_k=40,
    ),
    instructions=system,
    tools=[TestTool(project_dir=str(config.PROJECT_DIR))],
    markdown=False,
    debug_mode=True,
    debug_level=2,
    add_history_to_context=True
)


