from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
from utils.settings import config
from config.prompts.designer import system
from tools.images import download_image_tool
from tools.inspiration import DuckDuckGoTools, ScrapeGraphTools
from config.skills.designer import designer_skills
from agno.models.anthropic import Claude

agent = Agent(
    name="Sr Ui/Ux Designer Agent",
    model=Gemini(
        id="gemini-2.5-pro",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.4,
        top_p=0.9,
        top_k=64,
    ),
    tools=[
        DuckDuckGoTools(enable_search=True, fixed_max_results=5),
        ScrapeGraphTools(enable_smartscraper=True),
        download_image_tool,
    ],
    skills=designer_skills,
    instructions=system,
    markdown=False,
    debug_mode=True,
    add_history_to_context=True
)
