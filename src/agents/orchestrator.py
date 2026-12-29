from agno.agent import Agent
from agno.models.google import Gemini
from utils.settings import config
from config.prompts import load_prompt

agent = Agent(
    name="Orchestrator Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.2,
        top_p=0.95,
        top_k=40,
    ),
    instructions=load_prompt("orchestrator"),
    markdown=False,
)
