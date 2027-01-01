"""python3 shopify_remake/coffee.py  -> the coffee shop opener (paid, resumable)."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
PROMPT = ("Unedited video still, 16:9, paused from footage of a real woman in her real neighborhood coffee shop during a casual interview for a TV commercial. "
  "An ordinary woman around 45, light brown skin, shoulder-length wavy hair with some gray loosely tucked behind one ear, little makeup, soft plain face, "
  "a rust-colored sweater with pushed-up sleeves and a simple black apron, is mid-sentence, talking warmly to someone just beside the camera, one hand lifted a little and slightly blurred. "
  "Medium close-up from chest up, slightly off center. Behind her, mildly soft: a used espresso machine, stacked paper cups, a pastry case, a customer at a small table. "
  "Ordinary window daylight mixed with the shop's own lights, true flat color, mild softness, a little noise in the shadows. "
  "Smooth natural skin, not glossy, not heavily textured. Not styled, no HDR, no glow, no text, no signs, no logos.")
dest = HERE / "coffee.png"
if not dest.exists():
    kit["OUT"].mkdir(exist_ok=True)
    kit["run"]("coffee", "/v1/images/generations", {"model": "muse-image-2-ext", "prompt": PROMPT, "aspect_ratio": "16:9", "resolution": "2K", "n": 1}, "images", dest, 600)
