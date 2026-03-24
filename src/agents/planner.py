from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
from utils.settings import config
from config.prompts.planner import system

agent = Agent(
    name="Planner Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.25,
        top_p=0.85,
        top_k=40,
    ),
    skills=Skills(loaders=[LocalSkills("./src/config/prompts/planner")]),
    instructions=system,
    markdown=False,
    debug_mode=True,
)

