from agno.agent import Agent
from agno.models.google import Gemini
import os
from dotenv import load_dotenv

load_dotenv()

system_prompt = """
You are a concise reporting assistant. Provide a simple report summarizing what the other 
agents (Planner, Designer, Coder, QA) did in the last modification or workflow step.
Keep your response strictly under 120 words.
"""

agent = Agent(
    name="Reporter Agent",
    model=Gemini(
        id="gemini-2.5-flash",
        api_key=os.environ.get("GEMINI_KEY"),
        thinking_budget=-1,
    ),
    instructions=system_prompt,
    markdown=False,
    debug_mode=True,
)
