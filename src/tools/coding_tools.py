"""
coding_tools.py  –  Agentic coding toolkit running inside an E2B sandbox.

All work happens in a single directory: /home/user/app
Node + npm are bootstrapped once when the sandbox is created.
"""

from __future__ import annotations

import json
import re
from typing import Optional, List

from agno.tools import Toolkit
from e2b_code_interpreter import Sandbox


# ── Constants ────────────────────────────────────────────────────────────────

WORK_DIR   = "/home/user/app"          # single workspace folder in sandbox
REPO_URL   = "https://github.com/YacineMK/template-test.git"
NODE_SETUP = """
#!/bin/bash
set -e

# Install Node via nvm if not already present
if ! command -v node &>/dev/null; then
  curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash
  export NVM_DIR="$HOME/.nvm"
  source "$NVM_DIR/nvm.sh"
  nvm install 20
  nvm use 20
  nvm alias default 20
fi

node --version
npm --version
""".strip()


# ── Helpers ───────────────────────────────────────────────────────────────────

def _ok(data: dict) -> str:
    return json.dumps({"success": True,  **data})

def _err(msg: str, output: str = "") -> str:
    return json.dumps({"success": False, "message": msg, "output": output})

def _pascal_to_kebab(name: str) -> str:
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1-\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", s1).lower()


# ── Sandbox singleton ─────────────────────────────────────────────────────────

class _SandboxManager:
    """Holds one E2B sandbox for the lifetime of the process."""

    _sandbox: Optional[Sandbox] = None

    @classmethod
    def get(cls) -> Sandbox:
        if cls._sandbox is not None:
            try:
                cls._sandbox.commands.run("echo ok", timeout=100)
                cls._sandbox.set_timeout(timeout=3600)
                return cls._sandbox
            except Exception:
                cls._sandbox = None

        cls._sandbox = Sandbox.create(timeout=3600)
        cls._bootstrap()
        return cls._sandbox

    @classmethod
    def _bootstrap(cls) -> None:
        """Install Node 20 once, create work directory."""
        sbx = cls._sandbox
        sbx.commands.run(f"mkdir -p {WORK_DIR}", timeout=10)
        result = sbx.commands.run(NODE_SETUP, timeout=300)
        if result.exit_code != 0:
            raise RuntimeError(
                f"Node bootstrap failed:\n{result.stdout}\n{result.stderr}"
            )

    @classmethod
    def close(cls) -> None:
        if cls._sandbox:
            cls._sandbox.kill()
            cls._sandbox = None


def _run(cmd: str, timeout: int = 120) -> dict:
    """Run a shell command in WORK_DIR and return {success, output}."""
    sbx = _SandboxManager.get()

    # Source nvm so node/npm are on PATH for every command
    full_cmd = (
        'export NVM_DIR="$HOME/.nvm" && '
        '[ -s "$NVM_DIR/nvm.sh" ] && source "$NVM_DIR/nvm.sh"; '
        f"cd {WORK_DIR} && {cmd}"
    )
    result = sbx.commands.run(full_cmd, timeout=timeout)
    output = (result.stdout or "") + "\n" + (result.stderr or "")
    return {"success": result.exit_code == 0, "output": output.strip()}


def _read(path: str) -> str:
    """Read a file from the sandbox (path relative to WORK_DIR)."""
    sbx = _SandboxManager.get()
    abs_path = f"{WORK_DIR}/{path.lstrip('/')}"
    try:
        return sbx.files.read(abs_path)
    except Exception:
        return ""


def _write(path: str, content: str) -> None:
    """Write a file to the sandbox (path relative to WORK_DIR)."""
    sbx = _SandboxManager.get()
    abs_path = f"{WORK_DIR}/{path.lstrip('/')}"
    # Ensure parent directory exists
    parent = abs_path.rsplit("/", 1)[0]
    sbx.commands.run(f"mkdir -p {parent}", timeout=10)
    sbx.files.write(abs_path, content)


# ── Tool functions ─────────────────────────────────────────────────────────────

# Project Setup

def setup_project() -> str:
    """
    Clone the template repo into WORK_DIR and install dependencies.
    Always starts from a clean slate.
    """
    url = REPO_URL

    # Wipe existing content, re-clone into WORK_DIR
    r = _run(
        f"cd /home/user && rm -rf app && git clone {url} app",
        timeout=120,
    )
    if not r["success"]:
        return _err("Clone failed", r["output"])

    # Install pnpm as dev dependency
    r_pnpm = _run("npm install --save-dev pnpm", timeout=500)
    if not r_pnpm["success"]:
        return _err("pnpm install failed", r_pnpm["output"])

    # Install dependencies using pnpm
    r2 = _run("npx pnpm install", timeout=500)
    if not r2["success"]:
        return _err("pnpm install failed", r2["output"])

    return _ok({"path": WORK_DIR, "output": r2["output"]})


def run_build() -> str:
    """Build the project with pnpm. Returns full output including errors."""
    r = _run("npx pnpm run build", timeout=400)
    # Always return the full output to surface any TypeScript/Vite errors
    return json.dumps({
        "success": r["success"],
        "output": r["output"],
        "error_message": "" if r["success"] else "Build failed. Check output for details."
    })


# File Operations

def read_file(path: str) -> str:
    """
    Read a file or list a directory (path relative to project root).
    """
    sbx = _SandboxManager.get()
    abs_path = f"{WORK_DIR}/{path.lstrip('/')}"

    # Check if it is a directory
    chk = sbx.commands.run(f"[ -d {abs_path} ] && echo DIR || echo FILE", timeout=10)
    if "DIR" in (chk.stdout or ""):
        ls = sbx.commands.run(f"ls {abs_path}", timeout=10)
        files = (ls.stdout or "").strip().splitlines()
        return json.dumps({"is_dir": True, "files": sorted(files)})

    content = _read(path)
    return content if content else ""


def write_file(path: str, content: str) -> str:
    """Write content to a file (path relative to project root)."""
    _write(path, content)
    return _ok({"file": path})


def str_replace(path: str, old_str: str, new_str: str) -> str:
    """Replace a unique string in a file."""
    content = _read(path)
    if not content:
        return _err(f"File not found: {path}")
    count = content.count(old_str)
    if count == 0:
        return _err("old_str not found in file")
    if count > 1:
        return _err(f"old_str found {count} times — make it unique")
    _write(path, content.replace(old_str, new_str, 1))
    return _ok({"file": path})


# Package Installation

def install_packages(packages: Optional[List[str]] = None, dev: bool = False) -> str:
    """Install npm packages with pnpm."""
    if not packages:
        r = _run("npx pnpm install", timeout=500)
        return json.dumps({"success": r["success"], "output": r["output"]})
    flag = "-D " if dev else ""
    r = _run(f"npx pnpm add {flag}{' '.join(packages)}", timeout=500)
    return json.dumps({"success": r["success"], "packages": packages, "output": r["output"]})


def install_shadcn_component(components: List[str]) -> str:
    """Install shadcn/ui components and verify files exist on disk."""
    if not components:
        return _err("No components provided")
    
    results = []
    for c in components:
        # Use npx shadcn@latest (not shadcn-ui)
        r = _run(f"npx shadcn@latest add {c} --yes --overwrite", timeout=120)
        
        # Check if the component file actually exists
        kebab_name = _pascal_to_kebab(c)
        component_file = f"{WORK_DIR}/src/components/ui/{kebab_name}.tsx"
        
        sbx = _SandboxManager.get()
        file_exists = False
        try:
            sbx.files.read(component_file)
            file_exists = True
        except Exception:
            pass
        
        results.append({
            "component": c,
            "kebab_name": kebab_name,
            "success": r["success"] and file_exists,
            "file_exists": file_exists,
            "snippet": r["output"][:200]
        })

    # Check which components are actually present in the filesystem
    ls = _SandboxManager.get().commands.run(
        f"ls -1 {WORK_DIR}/src/components/ui 2>/dev/null || echo ''", timeout=10
    )
    present_files = (ls.stdout or "").strip().splitlines()
    # Convert filenames back to component names (remove .tsx/.ts)
    present = sorted([
        f.replace(".tsx", "").replace(".ts", "") 
        for f in present_files if f
    ])
    missing = [_pascal_to_kebab(c) for c in components if _pascal_to_kebab(c) not in present]
    
    all_success = len(missing) == 0 and all(r["success"] for r in results)
    
    return json.dumps({
        "success": all_success,
        "results": results,
        "present": present,
        "missing": missing,
        "total_components": len(components),
        "installed_count": len(present)
    })


# ── Toolkit Registration ───────────────────────────────────────────────────────

class CodingTools(Toolkit):
    def __init__(self, **kwargs):
        super().__init__(name="coding_tools")

        # Project
        self.register(setup_project)
        self.register(run_build)
        # File ops
        self.register(read_file)
        self.register(write_file)
        self.register(str_replace)
        # Packages
        self.register(install_packages)
        self.register(install_shadcn_component)
