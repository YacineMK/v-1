from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
from src.config.prompts.orchestrator import system

agent = Agent(
    name="Orchestrator Agent",
    model=Gemini(
        id="gemini-3-flash-preview",
        thinking_budget=-1,
        include_thoughts=True,
    ),
    skills=Skills(loaders=[LocalSkills("../config/prompts/orchestrator")]),
    instructions=system,
    markdown=False,
)
