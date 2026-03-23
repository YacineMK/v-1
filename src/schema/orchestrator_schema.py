from pydantic import BaseModel, field_validator
from typing import List, Literal, Union, Optional
from pydantic import RootModel


TypeEnum = Literal["single_product", "multi_product", "service"]
IndustryEnum = Literal["fitness", "beauty", "tech", "fashion", "food", "education", "other"]
GoalEnum = Literal["sell_product", "generate_leads", "book_calls", "subscribe"]
PageEnum = Literal[
    "landing",
    "products",
    "checkout_success",
    "checkout_fail",
    "about",
    "other"
]
DataSourceEnum = Literal["mock_data", "shop_api"]

IntentEnum = Literal[
    "design_change",
    "content_change",
    "structure_change",
    "bug_fix"
]

AgentEnum = Literal["planner", "designer", "coder", "qa"]

VibeEnum = Literal["modern", "minimal", "luxury", "playful", "corporate"]


class Question(BaseModel):
    id: str
    question: str
    type: Literal["select"]
    options: List[str]

    @field_validator("options")
    @classmethod
    def options_not_empty(cls, v):
        if not v:
            raise ValueError("options must not be empty")
        return v


class ProjectSpec(BaseModel):
    type: TypeEnum
    industry: IndustryEnum
    goal: GoalEnum
    pages_required: List[PageEnum]
    data_source: DataSourceEnum

    vibe: Optional[VibeEnum] = None
    color_preference: Optional[str] = None
    target_audience: Optional[str] = None
    brand_name: Optional[str] = None

    @field_validator("pages_required")
    @classmethod
    def validate_pages(cls, v, info):
        if "landing" not in v:
            raise ValueError("landing page is required")

        if "checkout_success" in v or "checkout_fail" in v:
            if not ("checkout_success" in v and "checkout_fail" in v):
                raise ValueError("both checkout_success and checkout_fail must be included")

        if info.data.get("type") == "multi_product" and "products" not in v:
            raise ValueError("multi_product requires products page")

        return v


class NeedInfoOutput(BaseModel):
    status: Literal["need_info"]
    questions: List[Question]

    @field_validator("questions")
    @classmethod
    def max_4_questions(cls, v):
        if len(v) > 4:
            raise ValueError("maximum 4 questions allowed")
        return v


class CreateProjectOutput(BaseModel):
    status: Literal["ready"]
    mode: Literal["create_project"]
    project_spec: ProjectSpec
    note: Optional[str] = None


class ModifyProjectOutput(BaseModel):
    status: Literal["ready"]
    mode: Literal["modify_project"]
    intent: IntentEnum
    agents_pipeline: List[AgentEnum]
    note: Optional[str] = None

    @field_validator("agents_pipeline")
    @classmethod
    def validate_pipeline(cls, v):
        if not v:
            raise ValueError("agents_pipeline cannot be empty")
        return v


class BlockedOutput(BaseModel):
    status: Literal["blocked"]
    reason: Literal["dashboard_not_supported"]
    message: str



class OrchestratorOutput(RootModel):
    root: Union[
        NeedInfoOutput,
        CreateProjectOutput,
        ModifyProjectOutput,
        BlockedOutput
    ]