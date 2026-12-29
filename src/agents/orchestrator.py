from typing import Literal

from agno.agent import Agent
from agno.models.google import Gemini
from pydantic import BaseModel

from config.prompts import load_prompt
from utils.settings import config


class Question(BaseModel):
    question: str
    options: list[str]


class ProjectSpec(BaseModel):
    type: Literal["single_product", "multi_product", "service"]
    industry: Literal["fitness", "beauty", "tech", "fashion", "food", "education", "other"]
    goal: Literal["sell_product", "generate_leads", "book_calls", "subscribe"]
    dark_mode: bool = False
    vibe: Literal["modern", "minimal", "luxury", "playful", "corporate"] | None = None
    color_preference: str | None = None
    target_audience: str | None = None
    brand_name: str | None = None


class Route(BaseModel):
    status: Literal["ready", "need_info", "blocked"]
    mode: Literal["create_project", "modify_project"] | None = None
    project_spec: ProjectSpec | None = None
    agents: list[Literal["planner", "designer", "coder"]] = []
    questions: list[Question] = []
    message: str | None = None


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
    output_schema=Route,
    markdown=False,
)
