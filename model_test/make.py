"""python3 model_test/make.py  -> same prompt on three other image models (paid, resumable)."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
PROMPT = ("Candid frame from documentary video, 16:9, medium close-up. The real owner of a small neighborhood coffee shop, an ordinary woman around 50, "
  "is talking to someone just off camera, caught mid-word with her mouth half open and one hand moving. Faded sweatshirt, stained apron, hair tied back carelessly with loose strands, "
  "no makeup, tired eyes, uneven skin. Behind her an ordinary worn cafe counter and espresso machine. Flat window daylight on one side, the other side of her face in shadow, "
  "slight motion blur on the hand, mild video softness and noise, muted true color. Not a posed portrait, not stock photography. No text, no logos.")
kit["OUT"].mkdir(exist_ok=True)
for name, model in (("banana", "gemini-nano-banana-3"), ("gpt", "gpt-image-2.6-sunburst"), ("seedream", "seedream-5-5")):
    dest = HERE / f"{name}.png"
    if dest.exists(): continue
    try:
        kit["run"](f"mt_{name}", "/v1/images/generations", {"model": model, "prompt": PROMPT, "size": "16:9", "resolution": "2K", "n": 1}, "images", dest, 170)
    except (Exception, SystemExit) as e:
        print(name, "failed:", e)
