from agno.workflow import Workflow, Step, Loop, StepOutput, Router
from src.agents.product import agent as product_agent  # orchestrator
from src.agents.planner import agent as planner
from src.agents.designer import agent as designer
from src.agents.developer import agent as coder
from src.agents.qa import agent as qa_agent
import json


def qa_pass_condition(outputs: list[StepOutput]) -> bool:
    for output in outputs:
        if output.content and "PASS" in output.content:
            return True
    return False


code_qa_loop = Loop(
    name="code_qa_loop",
    steps=[
        Step(name="coder", agent=coder, description="Write the code", add_workflow_history=True),
        Step(name="qa", agent=qa_agent, description="QA validation", add_workflow_history=True),
    ],
    end_condition=qa_pass_condition,
    max_iterations=5,
)


def route_pipeline(inputs) -> list[str]:
    raw = inputs.get("orchestrator_output", "{}")
    data = json.loads(raw) if isinstance(raw, str) else raw

    mode = data.get("mode")

    if mode == "create_project":
        return ["planner", "designer", "code_qa_loop"]

    if mode == "modify_project":
        pipeline = data.get("agents_pipeline", [])
        steps_to_run = []

        if "planner" in pipeline:
            steps_to_run.append("planner")

        if "designer" in pipeline:
            steps_to_run.append("designer")

        # Atomicity: coder or qa → always full loop, never one without the other
        if "coder" in pipeline or "qa" in pipeline:
            steps_to_run.append("code_qa_loop")

        return steps_to_run

    return []  



product_workflow = Workflow(
    name="Product Creation Pipeline",
    debug_mode=True,
    steps=[
        Step(
            name="orchestrator",
            agent=product_agent,
            description="Parse user intent and route pipeline",
        ),
        Router(
            name="pipeline_router",
            route_fn=route_pipeline,
        ),
        Step(name="planner", agent=planner, description="Plan the product", add_workflow_history=True),
        Step(name="designer", agent=designer, description="Design the product", add_workflow_history=True),
        code_qa_loop,
    ],
)