from agno.agent import Agent
from agno.models.google import Gemini
import os
from dotenv import load_dotenv

load_dotenv()
from src.config.prompts.qa import system
from src.tools.tests import Tests as TestTool


agent = Agent(
    name="QA Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=os.environ.get("GEMINI_KEY"),
        thinking_budget=-1,
        include_thoughts=True,
    ),
    instructions=system,
    tools=[TestTool(project_dir="/home/soyed/Documents/workspaces/app")],
    markdown=False,
    debug_mode=True,
)
