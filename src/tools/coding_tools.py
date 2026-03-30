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
from tmp import page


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


def _fix_tailwind_v4_apply(css: str) -> str:
    """
    Fix Tailwind v4 @apply issues in @layer base.
    
    In Tailwind v4, @apply inside @layer base cannot reference CSS-variable-based utilities.
    Convert @apply border-border → border-color: var(--border);
    Convert @apply text-foreground → color: var(--foreground);
    etc.
    """
    # Map of common @apply utilities to raw CSS variable equivalents
    apply_map = {
        r"@apply\s+border-border\b": "border-color: var(--border);",
        r"@apply\s+text-foreground\b": "color: var(--foreground);",
        r"@apply\s+bg-background\b": "background-color: var(--background);",
        r"@apply\s+outline-ring/50\b": "outline-color: color-mix(in oklch, var(--ring) 50%, transparent);",
    }
    
    # Replace @apply patterns with raw CSS
    result = css
    for pattern, replacement in apply_map.items():
        result = re.sub(pattern, replacement, result)
    
    # Fix @theme prefix: --color-* instead of --*
    # Only in @theme inline { ... } blocks
    theme_pattern = r"@theme\s+inline\s*\{([^}]+)\}"
    
    def fix_theme_block(match):
        theme_block = match.group(1)
        # Replace --border: with --color-border:, --ring: with --color-ring:, etc.
        fixed = re.sub(r"--(?!color-)(border|ring|background|foreground|primary|secondary):", 
                       lambda m: f"--color-{m.group(1)}:", theme_block)
        return f"@theme inline {{{fixed}}}"
    
    result = re.sub(theme_pattern, fix_theme_block, result, flags=re.DOTALL)
    
    return result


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


# ── Page & Component Creation ──────────────────────────────────────────────────

def create_page(name: str, path: Optional[str] = None) -> str:
    """
    Create a new page using the page template.
    
    Args:
        name: Page name (e.g., "Dashboard")
        path: URL path (e.g., "/dashboard"). Defaults to lowercase name.
    """
    url_path = (path or f"/{name.lower()}").strip()
    kebab_name = _pascal_to_kebab(name)
    
    # Write page file
    content = page.format(name=name, key=kebab_name, path=url_path)
    _write(f"src/pages/{name}.tsx", content)
    
    # Register in routes (if routes.tsx exists)
    routes_file = _read("src/routes.tsx")
    if routes_file:
        import_line = f'const {name}Page = lazy(() => import("@/pages/{name}"));'
        route_line  = f'      {{ path: "{url_path}", element: <{name}Page /> }},'
        
        if import_line not in routes_file:
            routes_file = routes_file.replace(
                "</head>", 
                f"{import_line}\n</head>"
            )
        if route_line not in routes_file:
            routes_file = routes_file.replace(
                '{ path: "*",',
                f"{route_line}\n      " + '{ path: "*",'
            )
        _write("src/routes.tsx", routes_file)
    
    return _ok({"page": name, "file": f"src/pages/{name}.tsx", "route": url_path})


def apply_globals_css(manifest_json_str: str) -> str:
    """Apply globals CSS from a designer manifest, preserving @theme inline syntax and fixing @apply issues."""
    try:
        manifest = json.loads(manifest_json_str)
    except Exception as e:
        return _err(f"Invalid JSON: {e}")

    cfg         = manifest.get("config_files", {})
    globals_css = cfg.get("globals_css", "")
    if not globals_css:
        return _err("config_files.globals_css missing")

    placeholders = re.findall(r"\[([A-Z_]+(?:\s+[A-Z_]+)*)\]", globals_css)
    if placeholders:
        return _err(f"Unresolved placeholders: {placeholders}")

    overrides = cfg.get("component_overrides_css", "")
    full_css = globals_css.rstrip()
    
    # Fix Tailwind v4 @apply issues BEFORE writing
    full_css = _fix_tailwind_v4_apply(full_css)
    
    # Preserve @theme inline { ... } syntax for Tailwind v4
    # DO NOT convert @theme inline { to @theme {
    if "@theme inline" in full_css:
        # Good - @theme inline syntax is already present
        pass
    elif "@theme {" in full_css and "@theme inline" not in full_css:
        # If someone incorrectly removed "inline", add it back
        full_css = full_css.replace("@theme {", "@theme inline {")
    
    if overrides and "@layer components" not in full_css:
        full_css += "\n\n" + overrides

    _write("src/index.css", full_css)

    # Inject Google Fonts
    google_imports = manifest.get("design_system", {}).get("typography", {}).get("google_imports", [])
    fonts_injected = 0
    html = _read("index.html")
    if google_imports and html and "fonts.googleapis.com" not in html:
        preconnect = (
            '    <link rel="preconnect" href="https://fonts.googleapis.com" />\n'
            '    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n'
        )
        links = "\n".join(f'    <link href="{u}" rel="stylesheet" />' for u in google_imports)
        _write("index.html", html.replace("</head>", f"{preconnect}{links}\n  </head>"))
        fonts_injected = len(google_imports)

    return _ok({"css": "src/index.css", "fonts_injected": fonts_injected})


def extract_component_manifest(manifest_json_str: str) -> str:
    """Extract shadcn component lists from a designer manifest."""
    try:
        manifest = json.loads(manifest_json_str)
    except Exception as e:
        return _err(f"Invalid JSON: {e}")

    shadcn_set: set = set()

    for entry in manifest.get("component_manifest", []):
        src = entry.get("source", "")
        if src == "shadcn":
            for p in entry.get("primitives", []):
                shadcn_set.add(_pascal_to_kebab(p))

    for layout in manifest.get("page_layouts", []):
        for sec in layout.get("sections", []):
            if sec.get("source") == "shadcn":
                for comp in sec.get("shadcn_components", []):
                    shadcn_set.add(_pascal_to_kebab(comp))

    return _ok({
        "shadcn_primitives": sorted(shadcn_set),
        "shadcn_count": len(shadcn_set),
    })


# Planner Blueprint Processing

def apply_planner_blueprint(blueprint_json_str: str) -> str:
    """Create pages + routes from a planner blueprint."""
    try:
        data = json.loads(blueprint_json_str)
    except Exception as e:
        return _err(f"Invalid JSON: {e}")

    bp    = data.get("product_blueprint") or data.get("planner_blueprint") or data
    pages = bp.get("pages", [])
    if not pages:
        return _err("No pages[] found — check blueprint shape")

    created = []
    for spec in pages:
        raw_name = spec.get("name", "")
        name     = raw_name.replace(" ", "").replace("-", "")
        path     = spec.get("path", f"/{name.lower()}")
        if name:
            result = json.loads(create_page(name, path))
            created.append({"name": name, "path": path,
                             "success": result.get("success"),
                             "message": result.get("message", "")})

    return _ok({"pages_created": created})


# ── Feature Scaffolding ────────────────────────────────────────────────────────

def scaffold_feature(
    domain: str,
    pages: Optional[List[str]] = None,
    shadcn_components: Optional[List[str]] = None,
    packages: Optional[List[str]] = None,
) -> str:
    """Scaffold a full feature: types, service, store, hooks, pages."""
    Pascal = domain[0].upper() + domain[1:]

    if packages:           install_packages(packages)
    if shadcn_components:  install_shadcn_component(shadcn_components)

    # Create feature directories
    for d in [
        "src/types", "src/services", "src/store",
        "src/hooks", f"src/components/{domain}",
    ]:
        _SandboxManager.get().commands.run(f"mkdir -p {WORK_DIR}/{d}", timeout=10)

    # types/{domain}.ts
    if not _read(f"src/types/{domain}.ts"):
        _write(
            f"src/types/{domain}.ts",
            f"export interface {Pascal} {{\n  id: number;\n}}\n\n"
            f"export interface {Pascal}Filters {{\n  limit?: number;\n  category?: string;\n}}\n",
        )

    # services/{domain}Service.ts
    if not _read(f"src/services/{domain}Service.ts"):
        _write(
            f"src/services/{domain}Service.ts",
            f'import {{ {Pascal} }} from "@/types/{domain}";\n\n'
            f"export async function get{Pascal}List(): Promise<{Pascal}[]> {{\n"
            f"  return [];\n}}\n",
        )

    # store/{domain}Store.ts
    if not _read(f"src/store/{domain}Store.ts"):
        _write(
            f"src/store/{domain}Store.ts",
            f'import {{ create }} from "zustand";\n\n'
            f"interface {Pascal}Store {{\n  items: unknown[];\n}}\n\n"
            f"export const use{Pascal}Store = create<{Pascal}Store>()(() => ({{ items: [] }}));\n",
        )

    if pages:
        for p in pages:
            create_page(p)

    return _ok({"feature": domain, "Pascal": Pascal})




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
        # Page & Component Creation
        self.register(create_page)
        # Designer manifest
        self.register(apply_globals_css)
        self.register(extract_component_manifest)
        # Planner blueprint
        self.register(apply_planner_blueprint)
        # Feature scaffolding
        self.register(scaffold_feature)