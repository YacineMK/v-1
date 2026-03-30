from pathlib import Path

_dir = Path(__file__).parent

page = (_dir / "page.template").read_text(encoding="utf-8")
