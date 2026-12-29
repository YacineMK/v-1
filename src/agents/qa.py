from agno.agent import Agent
from agno.models.google import Gemini
from utils.settings import config
from config.prompts import load_prompt
from infra.sandbox import Sandbox
from tools.coding_tools import CodingTools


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
        # Stops an endless fix loop from burning money.
        tool_call_limit=60,
    )
