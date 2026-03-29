from agno.agent import Agent
from agno.skills import Skills, LocalSkills
from agno.models.google import Gemini
from utils.settings import config
from config.prompts.planner import system
from config.skills.planner import planner_skills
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
    skills=planner_skills,
    instructions=system,
    markdown=False,
    debug_mode=True,
    debug_level=2,
    add_history_to_context=True
)

