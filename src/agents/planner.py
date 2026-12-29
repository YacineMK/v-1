from agno.agent import Agent
from agno.models.google import Gemini
from utils.settings import config
from config.prompts.planner import system
from agno.models.anthropic import Claude

agent = Agent(
    name="Planner Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.3,
        top_p=0.85,
        top_k=40,
    ),
    instructions=system,
    markdown=False,
    debug_mode=True,
    add_history_to_context=True
)

