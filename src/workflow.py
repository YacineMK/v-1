from agno.workflow import Workflow, Step
from agno.workflow.router import Router
from agno.workflow.loop import Loop
from agno.workflow.types import StepInput
from agents.orchestrator import agent as orchestrator  
from agents.planner import agent as planner
from agents.designer import agent as designer
from agents.developer import agent as coder
from agents.qa import agent as qa_agent
import json


def qa_pass_condition(step_input: StepInput) -> bool:
    content = step_input.get("qa", {}).get("content", "")
    return "PASS" in content if content else False


coder_step = Step(name="coder", agent=coder, description="Write the code", add_workflow_history=True)
qa_step = Step(name="qa", agent=qa_agent, description="QA validation", add_workflow_history=True)

code_qa_loop = Loop(
    name="code_qa_loop",
    steps=[coder_step, qa_step],
    end_condition=qa_pass_condition,
    max_iterations=5,
)


def route_pipeline(step_input: StepInput) -> list[str]:
    orchestrator_output = step_input.get("orchestrator", {})
    if isinstance(orchestrator_output, str):
        try:
            data = json.loads(orchestrator_output)
        except json.JSONDecodeError:
            return []
    else:
        data = orchestrator_output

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

        if "coder" in pipeline or "qa" in pipeline:
            steps_to_run.append("code_qa_loop")

        return steps_to_run

    return []


planner_step = Step(name="planner", agent=planner, description="Plan the product", add_workflow_history=True)
designer_step = Step(name="designer", agent=designer, description="Design the product", add_workflow_history=True)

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
            choices=[planner_step, designer_step, code_qa_loop],
        ),
    ],
)