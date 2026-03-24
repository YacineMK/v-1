from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
from utils.settings import config
from config.prompts.developer import system
from tools.coding import CodingTools

agent = Agent(
    name="Developer Agent",
    model=Gemini(
        id="gemini-3-flash-preview",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.2,
        top_p=0.95,
        top_k=40,
    ),
    skills=Skills(loaders=[LocalSkills("./src/config/prompts/developer")]),
    tools=[CodingTools()],
    instructions=system,
    markdown=False,
    debug_mode=True,
)
