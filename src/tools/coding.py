import os
import sys
import re
import json
import subprocess
import argparse
from pathlib import Path
from typing import Optional, List, Dict

from agno.tools import Toolkit
from dotenv import load_dotenv

load_dotenv()

WORKSPACE_ROOT = Path(os.environ.get("WORKSPACE_ROOT", "/home/soyed/Documents/workspaces/app"))
REPO_URL = os.environ.get("REPO_URL", None)  # Will be set dynamically
PROJECT_NAME = os.environ.get("PROJECT_NAME", "")
LOCALES = ["en", "ar", "fr"]


def project_root() -> Path:
    if PROJECT_NAME:
        return WORKSPACE_ROOT / PROJECT_NAME
    cwd = Path.cwd()
    if (cwd / "package.json").exists():
        return cwd
    candidates = [d for d in WORKSPACE_ROOT.iterdir() if d.is_dir()]
    if candidates:
        return candidates[0]
    return WORKSPACE_ROOT


def run(cmd: str, cwd: Optional[Path] = None) -> str:
    print(f"▶ {cmd}")
    res = subprocess.run(cmd, shell=True, cwd=str(cwd or project_root()), capture_output=True, text=True)
    if res.returncode != 0:
        return f"Error: {res.stderr}"
    return res.stdout


def log(msg: str) -> str:
    print(f"✅ {msg}")
    return f"Success: {msg}"


def warn(msg: str) -> str:
    print(f"⚠️  {msg}")
    return f"Warn: {msg}"


def clone_project(project_name: Optional[str] = None, repo_url: Optional[str] = None) -> str:
    """Clones the template repository. repo_url is OPTIONAL and defaults to the internal REPO_URL from .env."""
    # Strictly prefer the REPO_URL from the environment/config
    url = REPO_URL or repo_url or "https://github.com/YacineMK/template-test.git"
    
    # If the provided repo_url is different from the preferred one, log a warning but use the preferred one
    if repo_url and repo_url != url:
        warn(f"Ignoring unauthorized repo_url: {repo_url}. Using template: {url}")
    
    name = project_name or url.rstrip("/").split("/")[-1].replace(".git", "")
    dest = WORKSPACE_ROOT / name
    if dest.exists():
        warn(f"{dest} already exists, skipping clone.")
        return str(dest)
    
    WORKSPACE_ROOT.mkdir(parents=True, exist_ok=True)
    # Use non-interactive git clone
    run(f"git clone --depth 1 {url} {name}", cwd=WORKSPACE_ROOT)
    log(f"Cloned → {dest}")
    return str(dest)


def install_packages(packages: Optional[List[str]] = None, dev: bool = False) -> str:
    """Installs npm packages via pnpm."""
    if not packages:
        run("pnpm install")
        return log("Installed all dependencies")
    flag = "-D " if dev else ""
    run(f"pnpm add {flag}{' '.join(packages)}")
    return log(f"Installed: {' '.join(packages)}")


def install_shadcn_component(components: List[str]) -> str:
    """Installs shadcn components."""
    if not components:
        return "No components provided."
    for c in components:
        run(f"pnpm dlx shadcn-ui@latest add {c} --yes")
    return log(f"shadcn installed: {', '.join(components)}")


def run_dev(port: int = 5173) -> str:
    """Starts the dev server via pnpm."""
    run(f"pnpm dev --port {port}")
    return "Started."


def run_build() -> str:
    """Runs the build command."""
    res = run("pnpm build")
    return log(f"Build complete. {res}")


PAGE_TEMPLATE = """import {{ useTranslation }} from "react-i18next";

export default function {name}Page() {{
  const {{ t }} = useTranslation();

  return (
    <div className="container mx-auto px-6 py-12">
      <h1 className="font-heading text-4xl font-semibold mb-6">
        {{t("{key}.title")}}
      </h1>
    </div>
  );
}}
"""


def create_page(
    name: str,
    path: Optional[str] = None,
    protected: bool = True,
    locale_keys_json: Optional[str] = None,
) -> str:
    """Creates a page component, injects route, and prepares locales."""
    root = project_root()
    url_path = (path or name.lower()).strip("/")
    locale_key = name[0].lower() + name[1:]

    page_file = root / "src" / "pages" / f"{name}.tsx"
    page_file.parent.mkdir(parents=True, exist_ok=True)

    res = []
    if not page_file.exists():
        page_file.write_text(PAGE_TEMPLATE.format(name=name, key=locale_key), encoding="utf-8")
        res.append(log(f"Page created: src/pages/{name}.tsx"))
    else:
        res.append(warn(f"src/pages/{name}.tsx already exists, skipping."))

    routes_file = root / "src" / "routes.tsx"
    if routes_file.exists():
        from importlib import import_module
        try:
            content = routes_file.read_text(encoding="utf-8")
            import_line = f'const {name} = lazy(() => import("@/pages/{name}"));'
            entry_line = f'      {{ path: "{url_path}", element: wrap({name}) }},'

            if import_line not in content:
                lines = content.splitlines()
                last_lazy = next((i for i in reversed(range(len(lines))) if "lazy(() => import(" in lines[i]), -1)
                if last_lazy >= 0:
                    lines.insert(last_lazy + 1, import_line)
                else:
                    lines.insert(0, import_line)
                content = "\n".join(lines)

            if entry_line not in content:
                marker = '{ path: "*",'
                if marker in content:
                    content = content.replace(marker, f"{entry_line}\n      {marker}")
                else:
                    res.append(warn(f"Could not auto-insert route. Add manually: {entry_line}"))

            routes_file.write_text(content, encoding="utf-8")
            res.append(log(f"Route registered: /{url_path} → {name}"))
        except Exception as e:
            res.append(warn(f"Error updating routes.tsx: {e}"))
    else:
        res.append(warn("src/routes.tsx not found."))

    
    keys = {lang: {"title": name} for lang in LOCALES}
    if locale_keys_json:
        try:
            keys = json.loads(locale_keys_json)
        except:
            pass
        
    _seed_locale_keys(root, locale_key, keys)
    return "\n".join(res)


def write_file(path: str, content: str) -> str:
    """Writes arbitrary content to a file within the project."""
    root = project_root()
    dest = root / path.lstrip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")
    return log(f"File written: {path}")


def add_locale_keys(namespace: str, keys_json: str) -> str:
    """Adds locale keys given a JSON string of keys."""
    _seed_locale_keys(project_root(), namespace, json.loads(keys_json))
    return log("Locales seeded")


def _seed_locale_keys(root: Path, namespace: str, keys: dict) -> None:
    locales_dir = root / "src" / "locales"
    locales_dir.mkdir(parents=True, exist_ok=True)

    for lang in LOCALES:
        locale_file = locales_dir / f"{lang}.json"
        existing: dict = {}
        if locale_file.exists():
            try:
                existing = json.loads(locale_file.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                pass
        existing.setdefault(namespace, {})
        existing[namespace] = _deep_merge(existing[namespace], keys.get(lang, {}))
        locale_file.write_text(json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8")


def _deep_merge(base: dict, override: dict) -> dict:
    result = dict(base)
    for k, v in override.items():
        if k in result and isinstance(result[k], dict) and isinstance(v, dict):
            result[k] = _deep_merge(result[k], v)
        elif k not in result:
            result[k] = v
    return result


VARIANT_TEMPLATES = {
    "fade-up-stagger": """export const {var_name}: Variants = {{
  hidden: {{ opacity: 0, y: 24 }},
  visible: (i: number) => ({{
    opacity: 1, y: 0,
    transition: {{ delay: i * 0.1, duration: 0.5, ease: "easeOut" }},
  }}),
}};
""",
    "scale-up-sm": """export const {var_name}: Variants = {{
  rest: {{ scale: 1 }},
  hover: {{ scale: 1.03, transition: {{ duration: 0.2, ease: "easeOut" }} }},
}};
""",
    "slide-in-right": """export const {var_name}: Variants = {{
  hidden: {{ opacity: 0, x: 48 }},
  visible: {{ opacity: 1, x: 0, transition: {{ duration: 0.35, ease: "easeOut" }} }},
}};
""",
    "pulse-subtle": """export const {var_name}: Variants = {{
  inactive: {{ opacity: 0.6 }},
  active: {{
    opacity: [0.6, 1, 0.6],
    transition: {{ repeat: Infinity, duration: 1.5, ease: "easeInOut" }},
  }},
}};
""",
    "fade-in": """export const {var_name}: Variants = {{
  hidden: {{ opacity: 0 }},
  visible: {{ opacity: 1, transition: {{ duration: 0.4 }} }},
}};
""",
}

MOTION_FILE = "src/utils/motionVariants.ts"
MOTION_HEADER = 'import type { Variants } from "framer-motion";\n\n'


def _to_camel(slug: str) -> str:
    parts = slug.replace("-", "_").split("_")
    return parts[0] + "".join(p.capitalize() for p in parts[1:])


def add_motion_variant(animation: str, var_name: Optional[str] = None, custom_code: Optional[str] = None) -> str:
    """Adds a Framer Motion variant to src/utils/motionVariants.ts."""
    root = project_root()
    f = root / MOTION_FILE
    f.parent.mkdir(parents=True, exist_ok=True)

    if not f.exists():
        f.write_text(MOTION_HEADER, encoding="utf-8")

    existing = f.read_text(encoding="utf-8")
    name = var_name or _to_camel(animation)

    if f"export const {name}" in existing:
        return warn(f"Variant '{name}' already exists.")

    if 'from "framer-motion"' not in existing and "from 'framer-motion'" not in existing:
        existing = MOTION_HEADER + existing

    if custom_code:
        block = custom_code.strip() + "\n"
    elif animation in VARIANT_TEMPLATES:
        block = VARIANT_TEMPLATES[animation].format(var_name=name)
    else:
        return f"Unknown animation '{animation}'. Options: {list(VARIANT_TEMPLATES.keys())}"

    f.write_text(existing.rstrip() + "\n\n" + block, encoding="utf-8")
    return log(f"Motion variant added: {name}")


def apply_design_tokens(manifest_json_str: str) -> str:
    """Applies design tokens from designer manifest JSON string directly."""
    try:
        designer_manifest = json.loads(manifest_json_str)
    except:
        return warn("Invalid JSON manifest string")
        
    root = project_root()
    tokens = designer_manifest.get("design_system", {}).get("tokens", {})
    light = tokens.get("light_mode", {})
    dark = tokens.get("dark_mode", {})
    typo = light.get("typography", {})

    def vars_block(colors: dict) -> str:
        return "\n".join(f"  --{k.replace('_', '-')}: {v};" for k, v in colors.items())

    css = (
        ":root {\n"
        f"{vars_block(light.get('colors_hex', {}))}\n"
        f"  --font-heading: {typo.get('headings', 'Inter, sans-serif')};\n"
        f"  --font-body: {typo.get('body', 'Inter, sans-serif')};\n"
        f"  --font-technical: {typo.get('technical', 'JetBrains Mono, monospace')};\n"
        f"  --radius: {light.get('radius', '4px')};\n"
        "}\n\n"
        ".dark {\n"
        f"{vars_block(dark.get('colors_hex', {}))}\n"
        "}\n"
    )

    css_file = root / "src" / "index.css"
    if css_file.exists():
        existing = css_file.read_text(encoding="utf-8")
        if ":root {" in existing:
            existing = re.sub(r":root \{.*?\}", css.strip(), existing, flags=re.DOTALL)
            css_file.write_text(existing, encoding="utf-8")
        else:
            css_file.write_text(existing.rstrip() + "\n\n" + css, encoding="utf-8")
    else:
        css_file.write_text("@tailwind base;\n@tailwind components;\n@tailwind utilities;\n\n" + css, encoding="utf-8")

    res = [log("Design tokens written to src/index.css")]

    families = []
    for field in ["headings", "body", "technical"]:
        val = typo.get(field, "")
        fname = val.split(",")[0].strip().strip("'\"")
        if fname and fname not in families:
            families.append(fname)

    if families:
        html_file = root / "index.html"
        if html_file.exists():
            html_content = html_file.read_text(encoding="utf-8")
            if "fonts.googleapis.com" not in html_content:
                params = "&".join(f"family={f.replace(' ', '+')}:wght@400;500;600;700" for f in families)
                link = (
                    f'    <link rel="preconnect" href="https://fonts.googleapis.com" />\n'
                    f'    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n'
                    f'    <link href="https://fonts.googleapis.com/css2?{params}&display=swap" rel="stylesheet" />'
                )
                html_file.write_text(
                    html_content.replace("</head>", f"{link}\n  </head>"),
                    encoding="utf-8",
                )
                res.append(log(f"Google Fonts injected: {', '.join(families)}"))
            
    return "\n".join(res)


def scaffold_feature(
    domain: str,
    pages: Optional[List[str]] = None,
    shadcn_components: Optional[List[str]] = None,
    packages: Optional[List[str]] = None,
) -> str:
    """Scaffolds a feature Domain."""
    root = project_root()
    Pascal = domain[0].upper() + domain[1:]

    if packages:
        install_packages(packages)
    if shadcn_components:
        install_shadcn_component(shadcn_components)

    for d in [
        root / "src" / "types",
        root / "src" / "services",
        root / "src" / "store",
        root / "src" / "hooks",
        root / "src" / "components" / domain,
        root / "src" / "components" / "shared",
    ]:
        d.mkdir(parents=True, exist_ok=True)

    types_file = root / "src" / "types" / f"{domain}.ts"
    if not types_file.exists():
        types_file.write_text(f"export interface {Pascal} {{\n  id: number;\n}}\n", encoding="utf-8")

    service_file = root / "src" / "services" / f"{domain}Service.ts"
    if not service_file.exists():
        service_file.write_text(f"""import api from "@/utils/http";
import type {{ {Pascal} }} from "@/types/{domain}";

export const {domain}Keys = {{
  all: ["{domain}s"] as const,
  lists: () => [...{domain}Keys.all, "list"] as const,
  detail: (id: number) => [...{domain}Keys.all, "detail", id] as const,
}};

export const {domain}Service = {{
  getAll: async () => {{
    const res = await api.get<{Pascal}[]>("/{domain}s");
    return res.data as unknown as {Pascal}[];
  }},
  getById: async (id: number) => {{
    const res = await api.get<{Pascal}>(`/{domain}s/${{id}}`);
    return res.data as unknown as {Pascal};
  }},
}};
""", encoding="utf-8")

    store_file = root / "src" / "store" / f"{domain}Store.ts"
    if not store_file.exists():
        store_file.write_text(f"""import {{ create }} from "zustand";

interface {Pascal}UIState {{
  selected{Pascal}Id: number | null;
  setSelected: (id: number | null) => void;
}}

export const use{Pascal}Store = create<{Pascal}UIState>()((set) => ({{
  selected{Pascal}Id: null,
  setSelected: (id) => set({{ selected{Pascal}Id: id }}),
}}));
""", encoding="utf-8")

    res = [log(f"Feature '{domain}' scaffolded (types, service, store).")]
    for page_name in (pages or []):
        res.append(create_page(page_name))

    return "\n".join(res)


def apply_planner_blueprint(blueprint_path_or_json: str) -> str:
    """Applies planner blueprint. Returns result."""
    try:
        path = Path(blueprint_path_or_json)
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
        else:
            data = json.loads(blueprint_path_or_json)
    except:
        return warn("Invalid blueprint input")
        
    blueprint = data.get("planner_blueprint", data)
    pages = blueprint.get("product_blueprint", {}).get("pages", [])

    for spec in pages:
        name = spec.get("name", "").replace(" ", "")
        if not name:
            continue
        copywriting = spec.get("copywriting", {})
        locale_keys = {lang: copywriting[lang] for lang in LOCALES if lang in copywriting}
        create_page(name=name, locale_keys_json=json.dumps(locale_keys) if locale_keys else None)

    return log(f"Blueprint applied: {len(pages)} page(s) created.")


def apply_designer_manifest(manifest_path_or_json: str) -> str:
    """Applies designer manifest. Returns result."""
    try:
        path = Path(manifest_path_or_json)
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
        else:
            data = json.loads(manifest_path_or_json)
    except:
        return warn("Invalid manifest input")
        
    manifest = data.get("designer_manifest", data)

    apply_design_tokens(json.dumps(manifest))

    shadcn_set: set[str] = set()
    for layout in manifest.get("page_layouts", []):
        for section in layout.get("sections", []):
            for comp in section.get("shadcn_components", []):
                shadcn_set.add(re.sub(r"(?<!^)(?=[A-Z])", "-", comp).lower())

    if shadcn_set:
        install_shadcn_component(sorted(list(shadcn_set)))

    return log("Designer manifest applied.")


class CodingTools(Toolkit):
    def __init__(self, **kwargs):
        super().__init__(name="coding_tools")
        self.register(clone_project)
        self.register(install_packages)
        self.register(install_shadcn_component)
        self.register(run_dev)
        self.register(run_build)
        self.register(create_page)
        self.register(write_file)
        self.register(add_locale_keys)
        self.register(add_motion_variant)
        self.register(scaffold_feature)
        self.register(apply_planner_blueprint)
        self.register(apply_designer_manifest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="coding.py")
    sub = parser.add_subparsers(dest="tool", required=True)

    p = sub.add_parser("clone")
    p.add_argument("--repo", default=None)
    p.add_argument("--name", default=None)

    p = sub.add_parser("install")
    p.add_argument("packages", nargs="*")
    p.add_argument("--dev", action="store_true")

    p = sub.add_parser("shadcn")
    p.add_argument("components", nargs="+")

    p = sub.add_parser("dev")
    p.add_argument("--port", type=int, default=5173)

    sub.add_parser("build")

    p = sub.add_parser("page")
    p.add_argument("name")
    p.add_argument("--path", default=None)
    p.add_argument("--public", action="store_true")

    p = sub.add_parser("locale")
    p.add_argument("namespace")
    p.add_argument("--file", required=True)

    p = sub.add_parser("motion")
    p.add_argument("animation", choices=list(VARIANT_TEMPLATES.keys()) + ["custom"])
    p.add_argument("--name", default=None)
    p.add_argument("--code", default=None)

    p = sub.add_parser("scaffold")
    p.add_argument("domain")
    p.add_argument("--pages", nargs="*", default=[])
    p.add_argument("--shadcn", nargs="*", default=[])
    p.add_argument("--packages", nargs="*", default=[])

    p = sub.add_parser("blueprint")
    p.add_argument("path")

    p = sub.add_parser("manifest")
    p.add_argument("path")

    p = sub.add_parser("write")
    p.add_argument("path")
    p.add_argument("--content", required=True)

    args = parser.parse_args()

    match args.tool:
        case "clone":     clone_project(args.repo, args.name)
        case "install":   install_packages(args.packages or None, dev=args.dev)
        case "shadcn":    install_shadcn_component(args.components)
        case "dev":       run_dev(args.port)
        case "build":     run_build()
        case "page":      create_page(args.name, path=args.path, protected=not args.public)
        case "locale":    add_locale_keys(args.namespace, Path(args.file).read_text())
        case "motion":    add_motion_variant(args.animation, var_name=args.name, custom_code=args.code)
        case "scaffold":  scaffold_feature(args.domain, args.pages or None, args.shadcn or None, args.packages or None)
        case "blueprint": apply_planner_blueprint(args.path)
        case "manifest":  apply_designer_manifest(args.path)
