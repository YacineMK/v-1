from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
from utils.settings import config
from config.prompts.developer import system
from tools.coding_tools import CodingTools
from config.skills.developer import developer_skills
from agno.models.anthropic import Claude


agent = Agent(
    name="Developer Agent",
    model=Gemini(
        id="gemini-3-flash-preview",
        api_key=config.GOOGLE_API_KEY,
        temperature=0.2,
        top_p=0.95,
        top_k=40,
    ),
    # model=Claude(
    #     id="claude-sonnet-4-6",
    #     api_key=config.ANTHROPIC_API_KEY,
    #     temperature=0.2,
    #     top_p=0.95,
    #     top_k=40,
    # ),
    skills=developer_skills,
    tools=[CodingTools()],
    instructions=system,
    markdown=False,
    debug_mode=True,
    debug_level=2, 
    add_history_to_context=True,
)
