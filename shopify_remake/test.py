"""python3 shopify_remake/test.py  -> one more-real version of shot 1 (paid)."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
PROMPT = ("Unedited video still, 16:9, paused from 4K footage of a real person in their real small workshop, as used in a TV commercial before color grading. "
  "An ordinary man around 30 in a stretched knit beanie and smudged glasses, patchy stubble, a plain faded sweatshirt, is mid-way through trimming a candle wick, mouth a bit open in concentration, one hand slightly motion blurred. "
  "Simple room with only a normal amount of stuff: a scuffed table, a few candle jars, a paper towel roll, a cheap desk lamp, a blank stretch of painted wall with a light switch and an outlet. "
  "Dim ordinary evening room light plus the lamp, lamp slightly overexposed, shadows a little muddy and noisy, mild softness, flat contrast, true color. "
  "Framing slightly imperfect. Not styled, no set dressing, no HDR, no sharpening, no glow, no text, no logos.")
dest = HERE / "shot1_real.png"
if not dest.exists():
    kit["OUT"].mkdir(exist_ok=True)
    kit["run"]("shot1_real", "/v1/images/generations", {"model": "muse-image-2-ext", "prompt": PROMPT, "aspect_ratio": "16:9", "resolution": "2K", "n": 1}, "images", dest, 600)
