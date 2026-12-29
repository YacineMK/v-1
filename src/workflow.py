from agno.agent import Agent
from agno.run.base import RunStatus
from sqlalchemy.orm import Session

from agents.designer import agent as designer
from agents.developer import create_developer
from agents.orchestrator import Route, agent as orchestrator
from agents.planner import agent as planner
from agents.qa import create_qa
from infra.db.models import Chat
from infra.sandbox import Sandbox


def ask(agent: Agent, prompt: str):
    response = agent.run(prompt)
    # agno reports model errors as normal text, so check the status.
    if response.status == RunStatus.error or not response.content:
        raise RuntimeError(f"{agent.name} failed: {response.content}")
    return response.content


def run(session: Session, chat: Chat, conversation: str) -> tuple[str, str]:
    """Handle the last message of a conversation. Returns its final status and the reply."""
    route = ask(orchestrator, conversation)
    if not isinstance(route, Route):
        raise RuntimeError(f"Orchestrator returned an invalid answer: {route}")
    if route.status == "need_info":
        return "completed", "\n".join(f"{q.question} ({' / '.join(q.options)})" for q in route.questions)
    if route.status == "blocked":
        return "completed", route.message or "This request cannot be processed."

    first_build = chat.sandbox_id is None
    steps = ["planner", "designer", "coder"] if first_build or route.mode == "create_project" else route.agents
    brief = f"<request>\n{route.model_dump_json(exclude_none=True)}\n</request>\n\n<conversation>\n{conversation}\n</conversation>"

    # Commit after each step, so a failed build keeps the work already paid for.
    if "planner" in steps:
        chat.plan = ask(planner, f"{brief}\n\n<current_plan>\n{chat.plan}\n</current_plan>")
        session.commit()
    brief += f"\n\n<plan>\n{chat.plan}\n</plan>"
    if "designer" in steps:
        chat.design = ask(designer, f"{brief}\n\n<current_design>\n{chat.design}\n</current_design>")
        session.commit()
    brief += f"\n\n<design>\n{chat.design}\n</design>"

    if first_build:
        chat.sandbox_id = Sandbox.create().id
        session.commit()
    sandbox = Sandbox(chat.sandbox_id)
    sandbox.start()

    summary = ask(create_developer(sandbox), brief)
    ask(create_qa(sandbox), brief)

    build = sandbox.run("pnpm run build", timeout=300)
    if not build["success"]:
        return "failed", f"The site does not build yet:\n{build['output'][-2000:]}"
    note = f"\n\n{route.message}" if route.message else ""
    return "completed", f"{summary}{note}\n\nPreview: {sandbox.preview()['url']}"
