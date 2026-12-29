import json
import re
import shlex

from agno.tools import Toolkit

from infra.sandbox import Sandbox

MAX_OUTPUT = 20_000


def _kebab(name: str) -> str:
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "-", name).lower()


class CodingTools(Toolkit):
    """Lets an agent work on the project inside one sandbox."""

    def __init__(self, sandbox: Sandbox):
        self.sandbox = sandbox
        super().__init__(
            name="coding_tools",
            tools=[
                self.read_file,
                self.write_file,
                self.str_replace,
                self.install_packages,
                self.install_shadcn_components,
                self.run_build,
            ],
        )

    def _run(self, command: str, timeout: int) -> str:
        result = self.sandbox.run(command, timeout)
        return json.dumps({"success": result["success"], "output": result["output"][-MAX_OUTPUT:]})

    def read_file(self, path: str) -> str:
        """Read a file, or list a folder. The path is relative to the project root."""
        content = self.sandbox.read(path) if path.strip("./") else None
        if content is not None:
            return content
        files = self.sandbox.list(path)
        return f"Not found: {path}" if files is None else "\n".join(files)

    def write_file(self, path: str, content: str) -> str:
        """Create or overwrite a file. The path is relative to the project root."""
        self.sandbox.write(path, content)
        return f"Wrote {path}"

    def str_replace(self, path: str, old_str: str, new_str: str) -> str:
        """Replace a string that appears exactly once in a file."""
        content = self.sandbox.read(path)
        if content is None:
            return f"Not found: {path}"
        count = content.count(old_str)
        if count != 1:
            return f"old_str appears {count} times in {path}, it must appear exactly once"
        self.sandbox.write(path, content.replace(old_str, new_str))
        return f"Updated {path}"

    def install_packages(self, packages: list[str]) -> str:
        """Install npm packages."""
        return self._run(f"pnpm add {shlex.join(packages)}", 300)

    def install_shadcn_components(self, components: list[str]) -> str:
        """Install shadcn/ui components into src/components/ui, for example ["button", "alert-dialog"]."""
        names = [_kebab(name) for name in components]
        return self._run(f"pnpm exec shadcn add --yes --overwrite {shlex.join(names)}", 300)

    def run_build(self) -> str:
        """Type-check and build the project. Returns the full compiler output."""
        return self._run("pnpm run build", 300)
