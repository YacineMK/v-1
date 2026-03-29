import subprocess
import os
import json
from pathlib import Path
from agno.tools import Toolkit
from dotenv import load_dotenv
from utils.settings import config

load_dotenv()

class Tests(Toolkit):
    def __init__(self, project_dir: str = None, **kwargs):
        super().__init__(name="tests_manager")
        # Use provided project_dir, fallback to config.PROJECT_DIR
        if project_dir is None:
            project_dir = str(config.PROJECT_DIR)
        self.project_dir = os.path.expanduser(project_dir)
        
        self.register(self.run_build_test)
        self.register(self.run_lint_test)
        self.register(self.run_type_check)
        self.register(self.run_all)

    def _run_local_command(self, command: str) -> str:
        process = subprocess.Popen(
            command,
            shell=True,
            cwd=self.project_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        stdout, stderr = process.communicate()
        logs = stdout + "\\n" + stderr
        has_error = "error" in logs.lower() or process.returncode != 0
        return json.dumps({
            "success": not has_error,
            "logs": logs
        })

    def run_build_test(self) -> str:
        """Run build test locally."""
        return self._run_local_command("pnpm build")

    
    def run_lint_test(self) -> str:
        """Run lint test locally."""
        return self._run_local_command("pnpm lint")
    
    def run_type_check(self) -> str:
        """Run TypeScript check locally."""
        return self._run_local_command("npx tsc --noEmit")

    def run_all(self) -> str:
        """Run all test suite steps (build and dev) in docker and return logs."""
        build_result = json.loads(self.run_build_test())
        type_check_result = json.loads(self.run_type_check())
        lint_result = json.loads(self.run_lint_test())
        

        return json.dumps({
            "build": build_result,
            "type_check": type_check_result,
            "lint": lint_result
        })