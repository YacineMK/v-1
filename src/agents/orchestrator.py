from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
import os
from src.config.prompts.orchestrator import system
from src.tools.tests import Tests as TestTool
from src.tools.coding import CodingTools

agent = Agent(
    tools=[CodingTools(), TestTool(project_dir="/home/soyed/Documents/workspaces/app")],
    name="Orchestrator Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=os.environ.get("GEMINI_KEY"),
        thinking_budget=-1,
        include_thoughts=True,
    ),
    skills=Skills(loaders=[LocalSkills("./src/config/prompts/orchestrator")]),
    instructions=system,
    markdown=False,
    debug_mode=True,
)
