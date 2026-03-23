from pydantic import BaseModel, field_validator
from typing import List, Literal, Optional, Dict, Any


class TokenValue(BaseModel):
    name: str
    value: str


class DesignToken(BaseModel):
    category: str
    tokens: List[TokenValue]


class ShadcnComponent(BaseModel):
    component_name: str
    page: str
    props: Dict[str, Any]


class MotionVariant(BaseModel):
    name: str
    initial: Dict[str, Any]
    animate: Dict[str, Any]
    transition: Dict[str, Any]


class DesignManifest(BaseModel):
    status: Literal["ready"]
    design_system: Dict[str, Any]
    tokens: List[DesignToken]
    typography: Dict[str, str]
    spacing: Dict[str, str]
    shadcn_components: List[ShadcnComponent]
    motion_system: List[MotionVariant]
    color_palette: Dict[str, str]
    config_files: Dict[str, Any]
    note: Optional[str] = None

    @field_validator("shadcn_components")
    @classmethod
    def components_not_empty(cls, v):
        if not v:
            raise ValueError("shadcn_components must not be empty")
        return v
