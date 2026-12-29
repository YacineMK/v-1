import time

import httpx

from utils.settings import config

TEMPLATE_REPO = "https://github.com/YacineMK/template-test.git"
DEV_COMMAND = "[ -x node_modules/.bin/vite ] || pnpm install; pnpm exec vite --port 3000"

http = httpx.Client(
    base_url=config.SANDBOXD_URL,
    headers={"Authorization": f"Bearer {config.SANDBOXD_TOKEN}"},
    timeout=60,
)


class SandboxError(Exception):
    pass


def request(method: str, path: str, **kwargs) -> httpx.Response:
    response = http.request(method, path, **kwargs)
    if response.is_error:
        raise SandboxError(f"sandboxd {response.status_code}: {response.text}")
    return response


class Sandbox:
    """One site project running in sandboxd. File paths are relative to the project root."""

    def __init__(self, id: str):
        self.id = id

    @classmethod
    def create(cls) -> "Sandbox":
        """Start a sandbox with a fresh copy of the site template."""
        body = {
            "ports": [3000],
            "git": {"repo_url": TEMPLATE_REPO, "branch": "main"},
            "env": {"RUNTIMED_DEV_CMD": DEV_COMMAND},
        }
        return cls(request("POST", "/sandbox", json=body, timeout=300).json()["id"])

    def start(self, timeout: int = 300) -> None:
        """Wake the sandbox and wait for its dev server, which installs packages first."""
        request("POST", f"/v1/sandboxes/{self.id}/start")
        deadline = time.monotonic() + timeout
        while self.preview()["status"] != "ready":
            if time.monotonic() > deadline:
                raise SandboxError("The dev server did not start in time")
            time.sleep(2)

    def preview(self) -> dict:
        preview = request("GET", f"/v1/sandboxes/{self.id}").json()["preview"]
        return {"url": preview["url"], "status": preview["status"]}

    def run(self, command: str, timeout: int = 120) -> dict:
        """Run a shell command in the project root."""
        cmd = ["timeout", str(timeout), "bash", "-lc", f"cd ~/workspace/app && {command}"]
        result = request("POST", f"/sandbox/{self.id}/exec", json={"cmd": cmd}, timeout=timeout + 30).json()
        output = (result["stdout"] + "\n" + result["stderr"]).strip()
        if result["exit_code"] == 124:
            output += f"\nTimed out after {timeout} seconds"
        return {"success": result["exit_code"] == 0, "output": output}

    def list(self, path: str) -> list[str] | None:
        response = http.get(f"/v1/sandboxes/{self.id}/files", params={"path": path})
        if response.status_code == 404:
            return None
        return [entry["path"] for entry in response.raise_for_status().json()["entries"] or []]

    def read(self, path: str) -> str | None:
        response = http.get(f"/v1/sandboxes/{self.id}/files/content", params={"path": path})
        return None if response.status_code == 404 else response.raise_for_status().text

    def write(self, path: str, content: str) -> None:
        request("PUT", f"/v1/sandboxes/{self.id}/files", params={"path": path}, content=content.encode())

    def export(self) -> bytes:
        """The project source as a zip, without node_modules."""
        return request("GET", f"/v1/sandboxes/{self.id}/export").content
