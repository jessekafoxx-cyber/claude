"""python3 shopify_remake/real.py  -> the other seven shots, more real (paid, resumable)."""
import base64
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
LOOK = ("Unedited video still, 16:9, paused from 4K footage of real people in their real small workplace, as used in a TV commercial before color grading. "
  "Ordinary, unglamorous people with uneven skin and messy hair, caught mid-movement, a moving hand slightly motion blurred, nobody looking at the camera. "
  "Only a normal amount of stuff, with some blank wall. Ordinary room light as it really is, shadows a little muddy and noisy, mild softness, flat contrast, true color. "
  "Framing slightly imperfect. Not styled, no set dressing, no HDR, no sharpening, no glow, no text, no logos. ")
MAN = "The same man as in the reference image: thin, around 30, gray knit beanie, thin metal glasses, patchy reddish stubble, faded gray sweatshirt, same plain room, scuffed wood table and black desk lamp. "
SHOTS = {
 2: MAN + "View from behind his shoulder: he uses a cheap open laptop on the table showing a simple website with a few large photos of candles, candle jars beside it, evening.",
 3: "Wide shot from across a plain apartment room, people fairly small in frame: two sisters who look clearly different, one shorter with a blonde ponytail and a hoodie, one taller with short black hair and a t-shirt. One sits on a worn couch with a laptop on her knees, talking and gesturing with one hand; the other walks in behind holding a mug, glancing over at the screen. Faces soft at this distance. Dull window light.",
 4: "A woman around 40 in a faded red tank top holds up a freshly printed white t-shirt with a small flower design, checking it, in a plain garage print shop with a heat press and a few boxes, daylight from the open door.",
 5: "Medium-wide shot in a plain repair shop: an ordinary heavyset man around 60 with a clean-shaven soft face and a baseball cap, plain navy t-shirt, leans back against his workbench and looks down at a phone held naturally in one hand at chest height, screen facing away from the camera, a wooden chair he is fixing beside him. Relaxed, mid-blink. Smooth soft footage, ordinary skin, not weathered, not detailed.",
 6: "A woman around 45 in a blue work shirt, hair fully covered by a plain headscarf, disposable gloves, sets paper-wrapped chocolate bars in a row on a clean steel table in a small white-walled kitchen, one coworker behind with their back turned.",
 7: "A young man with curly hair carries a slightly leaning stack of cardboard boxes across a small plain stockroom, mid-step, side view, one foot blurred, fluorescent ceiling light.",
 8: MAN + "At night he stands holding a taped cardboard box, glancing down at the open laptop on the table with a small tired half smile, empty plain wall on the left side of the frame.",
}
ref = "data:image/png;base64," + base64.b64encode((HERE / "shot1_real.png").read_bytes()).decode()
kit["OUT"].mkdir(exist_ok=True)
for n, s in SHOTS.items():
    dest = HERE / f"shot{n}_real.png"
    if dest.exists(): continue
    body = {"model": "muse-image-2-ext", "prompt": LOOK + s, "aspect_ratio": "16:9", "resolution": "2K", "n": 1}
    if s.startswith(MAN): body["image_urls"] = [ref]
    kit["run"](f"shot{n}_real", "/v1/images/generations", body, "images", dest, 600)
