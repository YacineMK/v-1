"""
tests.py  –  Test / QA toolkit running inside the shared E2B sandbox.

Reuses the same _SandboxManager and WORK_DIR as coding_tools.py so
both toolkits always operate on the same project folder.
"""

from __future__ import annotations

import json

from agno.tools import Toolkit
from .coding_tools import _SandboxManager, _run, WORK_DIR   # shared sandbox


# ── Toolkit ────────────────────────────────────────────────────────────────────

class Tests(Toolkit):
    def __init__(self, **kwargs):
        super().__init__(name="tests_manager")

        self.register(self.run_build_test)
        self.register(self.run_lint_test)
        self.register(self.run_type_check)
        self.register(self.run_all)

    # ── Helpers ────────────────────────────────────────────────────────────────

    @staticmethod
    def _has_error(output: str, exit_ok: bool) -> bool:
        return not exit_ok or "error" in output.lower()

    # ── Individual tests ───────────────────────────────────────────────────────

    def run_build_test(self) -> str:
        """Build the project with pnpm and return success + logs."""
        r = _run("npx pnpm run build", timeout=600)
        return json.dumps({
            "success": r["success"] and "error" not in r["output"].lower(),
            "logs":    r["output"],
        })

    def run_lint_test(self) -> str:
        """Run ESLint via pnpm lint and return success + logs."""
        r = _run("npx pnpm run lint", timeout=60)
        return json.dumps({
            "success": r["success"] and "error" not in r["output"].lower(),
            "logs":    r["output"],
        })

    def run_type_check(self) -> str:
        """Run TypeScript compiler check (no emit) and return success + logs."""
        r = _run("npx tsc --noEmit", timeout=60)
        return json.dumps({
            "success": r["success"] and "error" not in r["output"].lower(),
            "logs":    r["output"],
        })

    def run_all(self) -> str:
        """Run build, type-check, and lint in sequence; return combined report."""
        build      = json.loads(self.run_build_test())
        type_check = json.loads(self.run_type_check())
        lint       = json.loads(self.run_lint_test())

        overall = build["success"] and type_check["success"] and lint["success"]

        return json.dumps({
            "success":    overall,
            "build":      build,
            "type_check": type_check,
            "lint":       lint,
        })