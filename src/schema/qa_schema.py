from pydantic import BaseModel, field_validator
from typing import List, Literal, Optional, Dict, Any


class TestCase(BaseModel):
    test_name: str
    status: Literal["passed", "failed", "skipped"]
    duration: float
    message: Optional[str] = None
    error_trace: Optional[str] = None


class TestCategory(BaseModel):
    category: str
    description: Optional[str] = None
    tests: List[TestCase]
    total_passed: int
    total_failed: int
    total_skipped: int

    @field_validator("tests")
    @classmethod
    def tests_not_empty(cls, v):
        if not v:
            raise ValueError("tests list cannot be empty")
        return v


class AccessibilityIssue(BaseModel):
    element: str
    issue: str
    severity: Literal["critical", "high", "medium", "low"]
    wcag_guideline: Optional[str] = None
    suggestion: Optional[str] = None


class PerformanceMetric(BaseModel):
    metric_name: str
    value: float
    unit: str
    threshold: float
    status: Literal["pass", "fail"]


class BrowserCompatibility(BaseModel):
    browser: str
    version: str
    status: Literal["pass", "fail", "partial"]
    issues: Optional[List[str]] = None


class QualityGate(BaseModel):
    name: str
    description: str
    passed: bool
    details: Optional[str] = None


class TestToolInfo(BaseModel):
    tool_name: str
    description: str
    command: str
    version: Optional[str] = None


class QAReport(BaseModel):
    status: Literal["passed", "failed", "warning"]
    mode: Literal["qa"]
    test_categories: List[TestCategory]
    overall_passed: int
    overall_failed: int
    overall_skipped: int
    accessibility_issues: List[AccessibilityIssue]
    performance_metrics: List[PerformanceMetric]
    browser_compatibility: List[BrowserCompatibility]
    quality_gates: List[QualityGate]
    code_coverage_percentage: Optional[float] = None
    test_coverage_percentage: Optional[float] = None
    total_issues: int
    critical_issues: int
    test_tools: List[TestToolInfo]
    summary: str
    recommendations: Optional[List[str]] = None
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

    @field_validator("quality_gates")
    @classmethod
    def gates_valid(cls, v):
        if not v:
            raise ValueError("at least one quality gate is required")
        return v
