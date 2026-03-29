from pydantic import BaseModel, field_validator
from typing import List, Literal, Optional, Dict, Any


class ColorToken(BaseModel):
    name: str
    hsl: str
    role: Optional[str] = None


class ColorPalette(BaseModel):
    anchor_hue: int
    light_mode: Dict[str, str]
    dark_mode: Dict[str, str]
    semantic: Dict[str, str]


class TypographyToken(BaseModel):
    name: str
    font_family: str
    size: str
    weight: int
    line_height: str
    letter_spacing: str


class TypographySystem(BaseModel):
    heading_font: str
    body_font: str
    mono_font: str
    arabic_font: Optional[str] = None
    tokens: List[TypographyToken]


class SpacingScale(BaseModel):
    base_unit: str
    scale: Dict[str, str]
    section_spacing: Dict[str, Dict[str, str]]
    component_spacing: Dict[str, str]


class BorderRadiusSystem(BaseModel):
    base: str
    card: str
    button: str
    input: str
    badge: str


class ShadowSystem(BaseModel):
    flat: str
    raised: str
    elevated: str
    high: str
    dramatic: str
    brand_glow: Optional[str] = None


class DesignPrinciples(BaseModel):
    border_radius: BorderRadiusSystem
    shadows: ShadowSystem
    grid_type: Literal["standard", "bento", "asymmetric", "full-bleed"]
    max_width: str
    whitespace: Literal["tight", "comfortable", "spacious"]
    hero_pattern: str


class AnimationEffect(BaseModel):
    element: str
    animation: str
    trigger: Literal["load", "scroll", "hover", "click"]
    duration: str
    easing: str
    delay: Optional[str] = None


class AnimationSystem(BaseModel):
    global_theme: str
    scroll_reveal: str
    hero_image_reveal: str
    hero_stagger_delay: str
    card_stagger_delay: str
    effects: List[AnimationEffect]
    forbidden: List[str]


class ImageSlot(BaseModel):
    slot: str
    description: str
    aspect_ratio: str
    style_keywords: List[str]
    search_query: str
    filename: str


class ComponentDesign(BaseModel):
    render_order: int
    name: str
    source: Literal["shadcn", "commercn", "custom"]
    aida_stage: Literal["awareness", "interest", "desire", "action"]
    install_command: Optional[str] = None
    shadcn_components: Optional[List[str]] = None
    layout_pattern: str
    grid_spec: str
    visual_treatment: str
    scroll_animation: str
    spacing: Dict[str, str]
    images_required: Optional[List[ImageSlot]] = None
    typography_note: Optional[str] = None
    motion_note: Optional[str] = None
    dark_mode_note: Optional[str] = None
    accessibility_note: Optional[str] = None


class ComponentManifest(BaseModel):
    name: str
    source: Literal["shadcn", "commercn", "custom"]
    primitives: List[str]
    install_command: Optional[str] = None


class ComponentRegistry(BaseModel):
    components: List[ComponentManifest]


class ConfigFiles(BaseModel):
    globals_css: Optional[str] = None
    components_json: Optional[Dict[str, Any]] = None
    component_overrides: Optional[Dict[str, str]] = None


class DarkModeSurfaceLevels(BaseModel):
    level_0: str
    level_1: str
    level_2: str
    level_3: str


class DarkModeSystem(BaseModel):
    dark_default: bool
    surface_levels: DarkModeSurfaceLevels
    shadows: Dict[str, str]
    component_adaptations: Dict[str, str]


class DesignManifest(BaseModel):
    status: Literal["ready"]
    mode: Literal["full_design", "patch_design"]
    design_identity: Dict[str, str]
    design_principles: DesignPrinciples
    color_palette: ColorPalette
    typography: TypographySystem
    spacing: SpacingScale
    animation: AnimationSystem
    dark_mode: DarkModeSystem
    page_designs: Dict[str, List[ComponentDesign]]
    component_manifest: List[ComponentManifest]
    config_files: ConfigFiles
    all_images_required: List[ImageSlot]
    note: Optional[str] = None

    @field_validator("page_designs")
    @classmethod
    def pages_not_empty(cls, v):
        if not v:
            raise ValueError("at least one page design required")
        return v

    @field_validator("page_designs")
    @classmethod
    def landing_page_required(cls, v):
        if "landing" not in v:
            raise ValueError("landing page design is required")
        return v

    @field_validator("component_manifest")
    @classmethod
    def manifest_not_empty(cls, v):
        if not v:
            raise ValueError("component manifest must contain at least one component")
        return v
