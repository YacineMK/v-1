from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
from utils.settings import config
from config.prompts.designer import system
from tools.lorem_flickr import get_image_url
from config.skills.designer import designer_skills
from agno.models.anthropic import Claude

agent = Agent(
    name="Sr Ui/Ux Designer Agent",
    model=Gemini(
        id="gemini-3-flash-preview",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.4,
        top_p=0.9,
        top_k=64,
    ),
    # model=Claude(
    #     id="claude-sonnet-4-6",
    #     api_key=config.ANTHROPIC_API_KEY,
    #     temperature=0.2,
    #     top_p=0.95,
    #     top_k=40,
    # ),
    tools=[get_image_url],
    skills=designer_skills,
    instructions=system,
    markdown=False,
    debug_mode=True,
    debug_level=2,
    add_history_to_context=True
)
