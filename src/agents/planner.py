from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
import os
from src.config.prompts.planner import system

agent = Agent(
    name="Planner Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=os.environ.get("GEMINI_KEY"),
        thinking_budget=-1,
        include_thoughts=True,
    ),
    skills=Skills(loaders=[LocalSkills("./src/config/prompts/planner")]),
    instructions=system,
    markdown=False,
    debug_mode=True,
)

