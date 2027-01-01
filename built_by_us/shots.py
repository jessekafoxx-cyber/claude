"""python3 built_by_us/shots.py  -> all six, staged like the reference film (paid, resumable)."""
import base64
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
LOOK = ("Frame from a cinematic national TV commercial about real business owners, 16:9, composed for a 2.4:1 widescreen crop with all heads and hands inside the middle band. "
  "Anamorphic cinema lens, muted warm grade, deep soft shadows, soft window side light, creamy blurred background on close shots, fine film grain. "
  "Real ordinary people of 2026, not models, natural skin, caught mid-performance with lively honest expression. Not glossy, not HDR, no text, no signs, no logos. ")
ECU = ("Extreme close-up with a wide lens very near the face: the face fills the middle of the frame, forehead cut off by the top edge, leaning in toward the camera, "
  "looking straight into the lens, mouth open mid-sentence, eyebrows slightly raised, as if letting the viewer in on something. ")
SHOTS = {
 1: ECU + "The same woman as in the reference image: wavy dark hair with gray, small stud earring, rust sweater, black apron. Her coffee shop a warm blur behind her.",
 2: ECU + "A barber around 55 with a gray short beard and reading glasses pushed up on his head, his barbershop a warm blur behind him.",
 3: "Straight-on medium-wide shot, three community food pantry volunteers standing in a row outside their glass storefront door: on the left a man around 50 laughing with his mouth wide open, in the middle a shorter woman with glasses and arms crossed, smiling into the camera, on the right a tall younger man with hands clasped in front, glancing sideways at the other two with a dry half smile. Dim evening reflections in the glass.",
 4: "Tight close-up of a woman baker's flour-dusted hands sliding a fresh loaf into a brown paper bag, her face soft above, laughing at someone off camera.",
 5: "Tight over-the-shoulder close-up of a bike repair shop owner's greasy hands holding a phone, the screen sharp and showing a simple website with a large photo of a bicycle and one button, the shop a warm blur behind.",
 6: "Perfectly straight-on symmetrical wide shot: a family of five, two parents and three young children, one child held on the mother's hip, the father holding the family cat, all posed close behind the glass display counter of their own cluttered book and stationery shop, looking into the camera, bright front windows behind, space above their heads.",
}
kit["OUT"].mkdir(exist_ok=True)
ref = "data:image/png;base64," + base64.b64encode((HERE.parent / "shopify_remake" / "coffee.png").read_bytes()).decode()
for n, s in SHOTS.items():
    dest = HERE / f"shot{n}.png"
    if dest.exists(): continue
    b = {"model": "muse-image-2-ext", "prompt": LOOK + s, "aspect_ratio": "16:9", "resolution": "2K", "n": 1}
    if n == 1: b["image_urls"] = [ref]
    kit["run"](f"film{n}", "/v1/images/generations", b, "images", dest, 600)
