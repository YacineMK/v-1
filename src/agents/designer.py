from agno.agent import Agent
from agno.models.google import Gemini

from config.prompts import load_prompt
from tools.images import get_image_url
from utils.settings import config

agent = Agent(
    name="Sr Ui/Ux Designer Agent",
    model=Gemini(
        id="gemini-3-flash-preview",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.4,
        top_p=0.9,
        top_k=64,
    ),
    tools=[get_image_url],
    instructions=load_prompt("designer"),
    markdown=False,
)
