from agno.agent import Agent
from agno.models.google import Gemini

from config.prompts import load_prompt
from utils.settings import config

agent = Agent(
    name="Planner Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.3,
        top_p=0.85,
        top_k=40,
    ),
    instructions=load_prompt("planner"),
    markdown=False,
)
