from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
from utils.settings import config
from config.prompts.designer import system

agent = Agent(
    name="Sr Ui/Ux Designer Agent",
    model=Gemini(
        id="gemini-3-flash-preview",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.5,
        top_p=0.9,
        top_k=64,
    ),
    skills=Skills(loaders=[LocalSkills("./src/config/prompts/designer")]),
    instructions=system,
    markdown=False,
    debug_mode=True,
)
