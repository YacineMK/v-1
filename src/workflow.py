from typing import List
import json

from agno.workflow import Workflow, Step
from agno.workflow.router import Router
from agno.workflow.types import StepInput, StepOutput

from agents.orchestrator import agent as orchestrator
from agents.planner import agent as planner
from agents.designer import agent as designer
from agents.developer import agent as coder
from agents.qa import agent as qa_agent


planner_step = Step(
    name="planner",
    agent=planner,
    description="Plan the product",
)

designer_step = Step(
    name="designer",
    agent=designer,
    description="Design the product",
)

coder_step = Step(
    name="coder",
    agent=coder,
    description="Write the code",
)

qa_step = Step(
    name="qa",
    agent=qa_agent,
    description="QA validation",
)


def route_pipeline(step_input: StepInput) -> List[Step]:
    content = step_input.previous_step_content or ""

    try:
        content = content.replace("```json\n", "").replace("\n```", "").strip()
        data = json.loads(content)
    except (json.JSONDecodeError, AttributeError):
        return []

    mode = data.get("mode")

    if mode == "create_project":
        return [planner_step, designer_step, coder_step, qa_step]

    if mode == "modify_project":
        pipeline = data.get("agents_pipeline", [])
        steps = []
        if "planner" in pipeline:
            steps.append(planner_step)
        if "designer" in pipeline:
            steps.append(designer_step)
        if "coder" in pipeline or "qa" in pipeline:
            # Always run QA after coder — no loop, just sequential
            steps.append(coder_step)
            steps.append(qa_step)
        return steps

    return []


product_workflow = Workflow(
    name="Product Creation Pipeline",
    debug_mode=True,
    steps=[
        Step(
            name="orchestrator",
            agent=orchestrator,
            description="Parse user intent and route pipeline",
        ),
        Router(
            name="pipeline_router",
            selector=route_pipeline,
            choices=[planner_step, designer_step, coder_step, qa_step],
        ),
    ],
)