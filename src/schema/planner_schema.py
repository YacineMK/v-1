from pydantic import BaseModel, field_validator
from typing import List, Literal, Optional, Dict, Any


class ComponentContent(BaseModel):
    image_description: Optional[str] = None
    badge_texts: Optional[List[str]] = None
    form_fields: Optional[List[str]] = None
    list_items: Optional[List[str]] = None
    faq_items: Optional[List[Dict[str, str]]] = None
    product_count: Optional[int] = None


class ComponentSpec(BaseModel):
    render_order: int
    name: str
    headline: Optional[str] = None
    subtext: Optional[str] = None
    cta_text: Optional[str] = None
    action_type: Optional[Literal["click", "submit_success", "submit_fail", "scroll", "external_redirect"]] = None
    redirect_page: Optional[str] = None
    other_content: Optional[ComponentContent] = None


class PageContent(BaseModel):
    title: str
    description: str
    components: List[ComponentSpec]

    @field_validator("components")
    @classmethod
    def components_not_empty(cls, v):
        if not v:
            raise ValueError("each page must have at least one component")
        return v

    @field_validator("components")
    @classmethod
    def valid_render_order(cls, v):
        orders = sorted([c.render_order for c in v])
        if orders != list(range(1, len(orders) + 1)):
            raise ValueError("render_order must be sequential integers starting from 1")
        return v


class NavigationFlow(BaseModel):
    from_page: str
    to_page: str
    trigger: str
    action: str


class BrandIdentity(BaseModel):
    name: str
    vibe: Literal["modern", "minimal", "luxury", "playful", "corporate"]
    color_palette: Optional[Dict[str, str]] = None
    industry: Optional[str] = None
    target_audience: Optional[str] = None


class PlannerBlueprint(BaseModel):
    status: Literal["ready"]
    mode: Literal["create_project", "modify_project"]
    pages: List[str]
    page_contents: Dict[str, PageContent]
    navigation_flows: List[NavigationFlow]
    content_language: Literal["ar", "en", "fr", "mixed"]
    brand_identity: BrandIdentity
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

    @field_validator("page_contents")
    @classmethod
    def all_pages_have_content(cls, v, info):
        if "pages" in info.data:
            missing = set(info.data["pages"]) - set(v.keys())
            if missing:
                raise ValueError(f"missing content for pages: {missing}")
        return v

    @field_validator("navigation_flows")
    @classmethod
    def flows_reference_valid_pages(cls, v, info):
        if "pages" in info.data:
            valid_pages = set(info.data["pages"])
            for flow in v:
                if flow.from_page not in valid_pages:
                    raise ValueError(f"unknown page in navigation: {flow.from_page}")
                if flow.to_page not in valid_pages:
                    raise ValueError(f"unknown page in navigation: {flow.to_page}")
        return v
