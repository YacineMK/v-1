from agno.agent import Agent
from agno.models.google import Gemini

from config.prompts import load_prompt
from infra.sandbox import Sandbox
from tools.coding_tools import CodingTools
from utils.settings import config


def create_qa(sandbox: Sandbox) -> Agent:
    return Agent(
        name="QA Agent",
        model=Gemini(
            id="gemini-3-flash-preview",
            api_key=config.GOOGLE_API_KEY,
            temperature=0.1,
            top_p=0.95,
            top_k=40,
        ),
        instructions=load_prompt("qa"),
        tools=[CodingTools(sandbox)],
        markdown=False,
        tool_call_limit=60,
    )
