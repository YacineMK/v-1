import os
import re
import json
import subprocess

from pathlib import Path
from typing import Optional, List

from agno.tools import Toolkit
from dotenv import load_dotenv
from tmp import page, service, store
from utils.settings import config

load_dotenv()

WORKSPACE_ROOT = config.WORKSPACE_ROOT
REPO_URL       = config.REPO_URL
PROJECT_NAME   = os.environ.get("PROJECT_NAME", "")

# Helpers

def project_root() -> Path:
    # Use PROJECT_DIR from config with fallback to WORKSPACE_ROOT
    return config.PROJECT_DIR


def _run(command: str, cwd: Optional[Path] = None) -> dict:
    proc = subprocess.Popen(
        command, shell=True,
        cwd=str(cwd or project_root()),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )
    stdout, stderr = proc.communicate()
    return {"success": proc.returncode == 0, "output": (stdout + stderr).strip()}


def _pascal_to_kebab(name: str) -> str:
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1-\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", s1).lower()

# Project Setup

def clone_project(project_name: Optional[str] = None, repo_url: Optional[str] = None) -> str:
    url  = repo_url or REPO_URL or "https://github.com/YacineMK/template-test.git"
    name = project_name or url.rstrip("/").split("/")[-1].replace(".git", "")
    dest = WORKSPACE_ROOT / name
    if dest.exists():
        return json.dumps({"success": False, "message": f"{dest} already exists"})
    WORKSPACE_ROOT.mkdir(parents=True, exist_ok=True)
    r = _run(f"git clone {url} {dest}")
    if r["success"]:
        _run("pnpm install", cwd=dest)
        # Update PROJECT_DIR in environment for subsequent operations
        os.environ["PROJECT_DIR"] = str(dest)
    return json.dumps({"success": r["success"], "path": str(dest), "output": r["output"]})


def run_build() -> str:
    r = _run("pnpm run build")
    return json.dumps({"success": r["success"], "output": r["output"]})

# File Operations

def read_file(path: str) -> str:
    dest = project_root() / path.lstrip("/")
    if dest.is_dir():
        return json.dumps({"is_dir": True, "files": sorted([f.name for f in dest.iterdir()])})
    return dest.read_text(encoding="utf-8") if dest.exists() else ""


def write_file(path: str, content: str) -> str:
    dest = project_root() / path.lstrip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")
    return json.dumps({"success": True, "file": path})


def str_replace(path: str, old_str: str, new_str: str) -> str:
    dest = project_root() / path.lstrip("/")
    if not dest.exists():
        return json.dumps({"success": False, "message": f"File not found: {path}"})
    content = dest.read_text(encoding="utf-8")
    count = content.count(old_str)
    if count == 0:
        return json.dumps({"success": False, "message": "old_str not found in file"})
    if count > 1:
        return json.dumps({"success": False, "message": f"old_str found {count} times — make it unique"})
    dest.write_text(content.replace(old_str, new_str, 1), encoding="utf-8")
    return json.dumps({"success": True, "file": path})

# Package Installation

def install_packages(packages: Optional[List[str]] = None, dev: bool = False) -> str:
    if not packages:
        r = _run("pnpm install")
        return json.dumps({"success": r["success"], "output": r["output"]})
    flag = "-D " if dev else ""
    r = _run(f"pnpm add {flag}{' '.join(packages)}")
    return json.dumps({"success": r["success"], "packages": packages, "output": r["output"]})


def install_shadcn_component(components: List[str]) -> str:
    if not components:
        return json.dumps({"success": False, "message": "No components provided"})
    results = []
    for c in components:
        r = _run(f"pnpm dlx shadcn@latest add {c} --yes --overwrite")
        results.append({"component": c, "success": r["success"], "snippet": r["output"][:150]})

    # Confirm presence
    ui_dir = project_root() / "src" / "components" / "ui"
    present  = sorted([f.stem for f in ui_dir.iterdir()]) if ui_dir.exists() else []
    missing  = [c for c in components if c not in present]
    return json.dumps({"success": len(missing) == 0, "results": results, "present": present, "missing": missing})


def install_commercn_components(install_commands: List[str]) -> str:
    if not install_commands:
        return json.dumps({"success": False, "message": "No install commands provided"})
    results = []
    for cmd in install_commands:
        clean = cmd.replace("npx shadcn@latest", "pnpm dlx shadcn@latest")
        if "--yes" not in clean:
            clean += " --yes --overwrite"
        r = _run(clean)
        block = (re.search(r"/r/([^.\"]+)\.json", cmd) or re.search(r"@commercn/([^\s\"]+)", cmd))
        block_name = block.group(1) if block else cmd[:40]
        results.append({"block": block_name, "success": r["success"], "snippet": r["output"][:150]})

    commercn_dir = project_root() / "src" / "components" / "commercn"
    present = sorted([f.stem for f in commercn_dir.iterdir()]) if commercn_dir.exists() else []
    return json.dumps({"success": all(r["success"] for r in results), "results": results, "commercn_dir": present})

# Designer Manifest Processing

def apply_globals_css(manifest_json_str: str) -> str:
    try:
        manifest = json.loads(manifest_json_str)
    except Exception as e:
        return json.dumps({"success": False, "message": f"Invalid JSON: {e}"})

    cfg = manifest.get("config_files", {})
    globals_css = cfg.get("globals_css", "")
    if not globals_css:
        return json.dumps({"success": False, "message": "config_files.globals_css missing"})

    placeholders = re.findall(r"\[([A-Z_]+(?:\s+[A-Z_]+)*)\]", globals_css)
    if placeholders:
        return json.dumps({"success": False, "message": f"Unresolved placeholders: {placeholders}"})

    # Append overrides
    overrides = cfg.get("component_overrides_css", "")
    full_css = globals_css.rstrip()
    if overrides and "@layer components" not in full_css:
        full_css += "\n\n" + overrides

    css_path = project_root() / "src" / "index.css"
    css_path.parent.mkdir(parents=True, exist_ok=True)
    css_path.write_text(full_css, encoding="utf-8")

    # Inject Google Fonts into index.html
    google_imports = manifest.get("design_system", {}).get("typography", {}).get("google_imports", [])
    html_path = project_root() / "index.html"
    fonts_injected = 0
    if google_imports and html_path.exists():
        html = html_path.read_text(encoding="utf-8")
        if "fonts.googleapis.com" not in html:
            preconnect = (
                '    <link rel="preconnect" href="https://fonts.googleapis.com" />\n'
                '    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n'
            )
            links = "\n".join(f'    <link href="{u}" rel="stylesheet" />' for u in google_imports)
            html_path.write_text(html.replace("</head>", f"{preconnect}{links}\n  </head>"), encoding="utf-8")
            fonts_injected = len(google_imports)

    return json.dumps({"success": True, "css": str(css_path), "fonts_injected": fonts_injected})


def extract_component_manifest(manifest_json_str: str) -> str:
    try:
        manifest = json.loads(manifest_json_str)
    except Exception as e:
        return json.dumps({"success": False, "message": f"Invalid JSON: {e}"})

    shadcn_set: set = set()
    commercn_cmds: list = []
    commercn_seen: set = set()

    for entry in manifest.get("component_manifest", []):
        src = entry.get("source", "")
        if src == "shadcn":
            for p in entry.get("primitives", []):
                shadcn_set.add(_pascal_to_kebab(p))
        elif src == "commercn":
            cmd = entry.get("install_command", "")
            if cmd and cmd not in commercn_seen:
                commercn_cmds.append(cmd)
                commercn_seen.add(cmd)

    # Supplement from page_layouts sections
    for layout in manifest.get("page_layouts", []):
        for sec in layout.get("sections", []):
            if sec.get("source") == "shadcn":
                for comp in sec.get("shadcn_components", []):
                    shadcn_set.add(_pascal_to_kebab(comp))
            elif sec.get("source") == "commercn":
                cmd = sec.get("install_command", "")
                if cmd and cmd not in commercn_seen:
                    commercn_cmds.append(cmd)
                    commercn_seen.add(cmd)

    return json.dumps({
        "success": True,
        "shadcn_primitives": sorted(shadcn_set),
        "commercn_commands": commercn_cmds,
        "shadcn_count": len(shadcn_set),
        "commercn_count": len(commercn_cmds),
    })


def write_image_map(image_manifest_json_str: str) -> str:
    try:
        data = json.loads(image_manifest_json_str)
    except Exception as e:
        return json.dumps({"success": False, "message": f"Invalid JSON: {e}"})

    entries = data.get("image_manifest", [])
    if not entries:
        return json.dumps({"success": False, "message": "image_manifest array is empty or missing"})

    lines = [
        "// Auto-generated from ImageManifest — do not edit manually",
        "// Import { IMAGES } from '@/assets/images' in every component that renders images",
        "export const IMAGES = {",
    ]
    slots = []
    for e in entries:
        slot = e.get("slot", "")
        path = e.get("path") or f"/images/{e.get('filename', '')}"
        if slot:
            lines.append(f'  {slot}: "{path}",')
            slots.append(slot)
    lines += ["} as const;", "", "export type ImageSlot = keyof typeof IMAGES;"]

    assets_dir = project_root() / "src" / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / "images.ts").write_text("\n".join(lines), encoding="utf-8")

    return json.dumps({"success": True, "file": "src/assets/images.ts", "slots": slots, "count": len(slots)})

# Planner Blueprint Processing

def apply_planner_blueprint(blueprint_json_str: str) -> str:
    try:
        data = json.loads(blueprint_json_str)
    except Exception as e:
        return json.dumps({"success": False, "message": f"Invalid JSON: {e}"})

    # Normalize nested shapes
    bp = data.get("product_blueprint") or data.get("planner_blueprint") or data
    pages = bp.get("pages", [])

    if not pages:
        return json.dumps({"success": False, "message": "No pages[] found — check blueprint shape"})

    created = []
    for spec in pages:
        raw_name = spec.get("name", "")
        name = raw_name.replace(" ", "").replace("-", "")
        path = spec.get("path", f"/{name.lower()}")
        if name:
            result = json.loads(create_page(name, path))
            created.append({"name": name, "path": path, "success": result.get("success"), "message": result.get("message", "")})

    return json.dumps({"success": True, "pages_created": created})


def create_page(name: str, path: Optional[str] = None) -> str:
    root = project_root()
    url_path = (path or f"/{name.lower()}").strip()

    page_file = root / "src" / "pages" / f"{name}.tsx"
    page_file.parent.mkdir(parents=True, exist_ok=True)

    if page_file.exists():
        return json.dumps({"success": False, "message": f"Page {name} already exists at {page_file}"})

    content = page.format(name=name, key=name.lower())
    page_file.write_text(content, encoding="utf-8")

    # Register in src/routes.tsx
    routes_file = root / "src" / "routes.tsx"
    if routes_file.exists():
        r = routes_file.read_text(encoding="utf-8")
        import_line = f'const {name}Page = lazy(() => import("@/pages/{name}"));'
        route_line  = f'      {{ path: "{url_path}", element: <{name}Page /> }},'

        if import_line not in r:
            lines = r.splitlines()
            insert_at = next((i for i in reversed(range(len(lines))) if "lazy(() => import(" in lines[i]), 0)
            lines.insert(insert_at + 1, import_line)
            r = "\n".join(lines)

        if route_line not in r:
            catch_all = '{ path: "*",'
            r = r.replace(catch_all, f"{route_line}\n      {catch_all}") if catch_all in r else r + f"\n// route: {route_line}"

        routes_file.write_text(r, encoding="utf-8")

    return json.dumps({"success": True, "page": name, "file": str(page_file), "route": url_path})

# Feature Scaffolding

def scaffold_feature(domain: str, pages: Optional[List[str]] = None,
                     shadcn_components: Optional[List[str]] = None,
                     packages: Optional[List[str]] = None) -> str:
    root    = project_root()
    Pascal  = domain[0].upper() + domain[1:]

    if packages:          install_packages(packages)
    if shadcn_components: install_shadcn_component(shadcn_components)

    for d in [root/"src"/"types", root/"src"/"services", root/"src"/"store",
              root/"src"/"hooks", root/"src"/"components"/domain]:
        d.mkdir(parents=True, exist_ok=True)

    # types/{domain}.ts
    tf = root / "src" / "types" / f"{domain}.ts"
    if not tf.exists():
        tf.write_text(
            f"export interface {Pascal} {{\n  id: number;\n}}\n\n"
            f"export interface {Pascal}Filters {{\n  limit?: number;\n  category?: string;\n}}\n",
            encoding="utf-8"
        )

    # services/{domain}Service.ts with template
    sf = root / "src" / "services" / f"{domain}Service.ts"
    if not sf.exists():
        content = service.format(Pascal=Pascal, domain=domain)
        sf.write_text(content, encoding="utf-8")

    # store/{domain}Store.ts with template
    st = root / "src" / "store" / f"{domain}Store.ts"
    if not st.exists():
        content = store.format(Pascal=Pascal)
        st.write_text(content, encoding="utf-8")

    if pages:
        for p in pages:
            create_page(p)

    return json.dumps({"success": True, "feature": domain, "Pascal": Pascal})

# Utility Writers

def write_scroll_reveal_hook() -> str:
    return write_file("src/hooks/useScrollReveal.ts",
        'import { useEffect, useRef } from "react";\n\n'
        'export function useScrollReveal(options?: IntersectionObserverInit) {\n'
        '  const ref = useRef<HTMLElement>(null);\n'
        '  useEffect(() => {\n'
        '    const el = ref.current;\n'
        '    if (!el) return;\n'
        '    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {\n'
        '      el.style.opacity = "1";\n'
        '      el.style.transform = "none";\n'
        '      return;\n'
        '    }\n'
        '    const obs = new IntersectionObserver(([entry]) => {\n'
        '      if (entry.isIntersecting) {\n'
        '        el.classList.add("animate-reveal-up");\n'
        '        obs.disconnect();\n'
        '      }\n'
        '    }, { threshold: 0.15, ...options });\n'
        '    obs.observe(el);\n'
        '    return () => obs.disconnect();\n'
        '  }, []);\n'
        '  return ref;\n'
        '}\n'
    )


def write_utils_cn() -> str:
    dest = project_root() / "src" / "lib" / "utils.ts"
    if dest.exists() and "cn(" in dest.read_text(encoding="utf-8"):
        return json.dumps({"success": True, "message": "cn() already present"})
    return write_file("src/lib/utils.ts",
        'import { clsx, type ClassValue } from "clsx";\n'
        'import { twMerge } from "tailwind-merge";\n\n'
        'export function cn(...inputs: ClassValue[]) {\n'
        '  return twMerge(clsx(inputs));\n'
        '}\n'
    )

# Toolkit Registration

class CodingTools(Toolkit):
    def __init__(self, **kwargs):
        super().__init__(name="coding_tools")
        # Project
        self.register(clone_project)
        self.register(run_build)
        # File ops
        self.register(read_file)
        self.register(write_file)
        self.register(str_replace)
        # Packages
        self.register(install_packages)
        self.register(install_shadcn_component)
        self.register(install_commercn_components)
        # Designer manifest → CSS + component lists
        self.register(apply_globals_css)
        self.register(extract_component_manifest)
        self.register(write_image_map)
        # Planner blueprint → pages + routes
        self.register(apply_planner_blueprint)
        self.register(create_page)
        # Feature scaffolding
        self.register(scaffold_feature)
        # Utility writers
        self.register(write_scroll_reveal_hook)
        self.register(write_utils_cn)