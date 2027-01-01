"""python3 built_by_us/real.py  -> plain-footage version of the six frames (paid, resumable)."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
LOOK = ("Unedited video still, 16:9, paused from raw 4K footage of real people in their real small business, before any color grading. Keep heads inside the middle of the frame. "
  "Plain ordinary people you would pass at the grocery store, average looks, uneven skin, tired eyes, flat messy hair, wrinkled everyday clothes. "
  "Ordinary flat room light, neutral true color, low contrast, whole scene fairly sharp with no creamy blur, a little sensor noise, slight motion blur on whatever moves. "
  "Plain walls and a normal amount of stuff, framing a bit imperfect. Not cinematic, not warm graded, not styled, no HDR, no glow, no text, no signs, no logos. ")
SHOTS = {
 1: "A coffee shop owner, a woman around 50 with graying dark hair pulled back badly, stands close to the camera at her counter, head and shoulders, caught mid-word explaining something straight into the lens, one eyebrow up.",
 2: "A heavyset bald barber around 55 in a plain black t-shirt leans on his barber chair fairly close to the camera, head and shoulders, mid-sentence into the lens with a half grin, plain barbershop mirror behind.",
 3: "Three food pantry volunteers stand unevenly outside a plain brick and glass door on a cloudy day: an older man caught laughing with eyes shut, a short woman with arms crossed squinting, a lanky young man looking sideways at them. Mismatched old clothes, no matching aprons.",
 4: "A baker, a plain woman around 40 in a stained t-shirt and hair net, pushes a loaf into a brown paper bag on a steel table under fluorescent light, glancing up and talking to someone off camera.",
 5: "Over the shoulder of a bike repair worker holding an ordinary phone with a scratched case, the screen showing a simple website with a photo of a bicycle and one button, plain cluttered workbench, daylight.",
 6: "Family of a tiny neighborhood stationery shop behind a worn counter: a balding short dad, a tired mom with glasses, and two kids, one looking away and one mid-blink, not everyone smiling at once, plain fluorescent light, simple shelves.",
}
kit["OUT"].mkdir(exist_ok=True)
for n, s in SHOTS.items():
    dest = HERE / f"real{n}.png"
    if not dest.exists():
        kit["run"](f"raw{n}", "/v1/images/generations", {"model": "muse-image-2-ext", "prompt": LOOK + s, "aspect_ratio": "16:9", "resolution": "2K", "n": 1}, "images", dest, 600)
