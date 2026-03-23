from agno.workflow import Workflow, Step, StepOutput, StepInput, Router, Loop
from src.agents.planner import agent as planner
from src.agents.designer import agent as designer
from src.agents.developer import agent as coder
from src.agents.qa import agent as qa_agent

def qa_pass_condition(outputs: list[StepOutput]) -> bool:
    for output in outputs:
        if output.content and "PASS" in output.content:
            return True  # Break the loop
    return False  # Continue looping

product_workflow = Workflow(
    name="Product Creation Pipeline",
    debug_mode=True,
    steps=[
        Step(name="planner", agent=planner, description="Plan the product"),
        Step(name="designer", agent=designer, description="Design the product", add_workflow_history=True),
        Loop(
            name="Code-QA Loop",
            steps=[
                Step(name="coder", agent=coder, description="Write the code", add_workflow_history=True),
                Step(name="qa", agent=qa_agent, description="QA validation", add_workflow_history=True)
            ],
            end_condition=qa_pass_condition,
            max_iterations=3,
        )
    ],
)
