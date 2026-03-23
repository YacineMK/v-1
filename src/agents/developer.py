from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
import os
from src.config.prompts.developer import system
from src.tools.coding import CodingTools

agent = Agent(
    name="Developer Agent",
    model=Gemini(
        id="gemini-3-flash-preview",
        api_key=os.environ.get("GEMINI_KEY"),
        thinking_budget=-1,
        include_thoughts=True,
    ),
    skills=Skills(loaders=[LocalSkills("./src/config/prompts/developer")]),
    tools=[CodingTools()],
    instructions=system,
    markdown=False,
    debug_mode=True,
)
