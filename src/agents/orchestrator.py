from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
from utils.settings import config
from config.prompts.orchestrator import system
from tools.tests import Tests as TestTool
from tools.coding_tools import CodingTools
from agno.models.anthropic import Claude

agent = Agent(
    name="Orchestrator Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.2,
        top_p=0.95,
        top_k=40,
    ),
    instructions=system,
    markdown=False,
    debug_mode=True,
    debug_level=2,
)
