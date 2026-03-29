from pathlib import Path

_dir = Path(__file__).parent
system = (_dir / "system.xml").read_text(encoding="utf-8")
