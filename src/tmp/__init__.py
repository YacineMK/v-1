from pathlib import Path

_dir = Path(__file__).parent

page = (_dir / "page.template").read_text(encoding="utf-8")
service = (_dir / "service.template").read_text(encoding="utf-8")
store = (_dir / "store.template").read_text(encoding="utf-8")
design_tokens = (_dir / "design_tokens.template").read_text(encoding="utf-8")
lorem_flickr = (_dir / "loremFlickr.template").read_text(encoding="utf-8")
