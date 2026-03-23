import subprocess
import os
import json
from agno.tools import Toolkit

class Tests(Toolkit):
    def __init__(self, project_dir="/home/soyed/Documents/workspaces/app", **kwargs):
        super().__init__(name="tests_manager")
        self.project_dir = os.path.expanduser(project_dir)
        
        self.register(self.run_build_test)
        self.register(self.run_dev_test)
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

    def run_dev_test(self) -> str:
        """Run dev test locally."""
        return self._run_local_command("pnpm dev")
    
    def run_lint_test(self) -> str:
        """Run lint test locally."""
        return self._run_local_command("pnpm lint")
    
    def run_type_check(self) -> str:
        """Run TypeScript check locally."""
        return self._run_local_command("npx tsc --noEmit")

    def run_all(self) -> str:
        """Run all test suite steps (build and dev) in docker and return logs."""
        import json
        build_result = json.loads(self.run_build_test())
        dev_result = json.loads(self.run_dev_test())

        return json.dumps({
            "build": build_result,
            "dev": dev_result
        })