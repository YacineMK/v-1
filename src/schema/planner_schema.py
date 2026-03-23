from pydantic import BaseModel, field_validator
from typing import List, Literal, Optional, Dict, Any


class PageContent(BaseModel):
    title: str
    description: str
    sections: List[Dict[str, Any]]


class NavigationFlow(BaseModel):
    from_page: str
    to_page: str
    trigger: str
    action: str


class ComponentSpec(BaseModel):
    name: str
    type: str
    props: Dict[str, Any]


class PlannerBlueprint(BaseModel):
    status: Literal["ready"]
    pages: List[str]
    page_contents: Dict[str, PageContent]
    components: List[ComponentSpec]
    navigation_flows: List[NavigationFlow]
    content_language: Literal["ar", "fr", "mixed"]
    brand_identity: Dict[str, str]
    note: Optional[str] = None

    @field_validator("pages")
    @classmethod
    def pages_not_empty(cls, v):
        if not v:
            raise ValueError("pages must not be empty")
        return v

    @field_validator("pages")
    @classmethod
    def landing_required(cls, v):
        if "landing" not in v:
            raise ValueError("landing page is required")
        return v
