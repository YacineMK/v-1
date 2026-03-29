from pathlib import Path

_dir = Path(__file__).parent

page = (_dir / "page.template").read_text(encoding="utf-8")
service = (_dir / "service.template").read_text(encoding="utf-8")
store = (_dir / "store.template").read_text(encoding="utf-8")
design_tokens = (_dir / "design_tokens.template").read_text(encoding="utf-8")
motion_fade_up_stagger = (_dir / "motion_fade_up_stagger.template").read_text(encoding="utf-8")
motion_scale_up_sm = (_dir / "motion_scale_up_sm.template").read_text(encoding="utf-8")
motion_slide_in_right = (_dir / "motion_slide_in_right.template").read_text(encoding="utf-8")
motion_pulse_subtle = (_dir / "motion_pulse_subtle.template").read_text(encoding="utf-8")
motion_fade_in = (_dir / "motion_fade_in.template").read_text(encoding="utf-8")
