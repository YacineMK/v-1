from pydantic import BaseModel, field_validator
from typing import List, Literal, Optional, Dict, Any


class TestResult(BaseModel):
    test_name: str
    status: Literal["passed", "failed", "skipped"]
    duration: float
    message: Optional[str] = None


class TestCategory(BaseModel):
    category: str
    tests: List[TestResult]
    total_passed: int
    total_failed: int


class TestToolInfo(BaseModel):
    tool_name: str
    description: str
    command: str


class QAOutput(BaseModel):
    status: Literal["ready", "testing", "completed"]
    mode: Literal["qa"]
    test_categories: List[TestCategory]
    test_tools: List[TestToolInfo]
    overall_passed: int
    overall_failed: int
    coverage_percentage: Optional[float] = None
    note: Optional[str] = None

    @field_validator("test_categories")
    @classmethod
    def categories_not_empty(cls, v):
        if not v:
            raise ValueError("test_categories must not be empty")
        return v

    @field_validator("test_tools")
    @classmethod
    def tools_not_empty(cls, v):
        if not v:
            raise ValueError("test_tools must not be empty")
        return v
