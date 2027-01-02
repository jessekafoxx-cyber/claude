"""python3 landscaper2/story.py  -> remaining six shots (paid, resumable), then the softened 8-shot board."""
import base64, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = Path(__file__).resolve().parent
src = (HERE / "make.py").read_text().split("SHOTS = {")[0]
exec(src)   # loads run.py helpers, LOOK, TAIL, OWNER
MAN = "The same man as in the reference image: same face, shaved head and short reddish beard. "
HOME = "At an ordinary lived-in family house with siding, windows, a porch and kids' things in the yard. "
S = {
 1: HOME + "Low hard morning sun, lens flare. He stands with three mismatched crew members around plans spread on a pickup tailgate in the driveway, mid-conversation, faces partly shadowed, a roll of landscape fabric large and blurred in the foreground.",
 2: HOME + "Younger and alone, in a faded gray t-shirt, he pushes an old dented red mower across the overgrown front lawn, seen from across the street past a blurred parked car, head down, sweating.",
 3: "Night, a small real family kitchen lit by one lamp. Seen over his shoulder from behind, slightly blurred, he holds a phone showing a simple website with a large photo of a mowed lawn and one big green button; dirty thumb on the screen, dishes on the table.",
 4: "Shot through the dusty windshield with reflections, he sits in his old pickup parked in a residential driveway, looking down at his phone, a grin just starting, mower in the truck bed.",
 5: HOME + "A flatbed delivers a strapped pallet of stone pavers to the driveway; he signs the driver's clipboard with his back half to camera while a crew member cuts the strap, a blurred fence post in the foreground.",
 7: HOME + "In the finished backyard with fresh sod and a stone patio, seen past a blurred shrub, he and the homeowner, a woman around 65 in a cardigan, walk side by side looking down at the new garden as she points at it.",
}
HOUSE = ("The house is in the same style as the house in the first reference image: warm tan siding, stone front, timber gables, finished and lived-in, in warm low sunlight. "
         "The owner has the face of the man in the second reference image. ")
def uri(f): return "data:image/png;base64," + base64.b64encode((HERE / f).read_bytes()).decode()
JOB = {
 1: S[1].replace(HOME, ""),
 5: S[5].replace(HOME, ""),
 6: "In the backyard, three landscapers of different ages in dusty caps and dark work layers heave a heavy stone fountain bowl onto its pedestal on the torn-up lawn, heads down, seen from low and to the side, a wheelbarrow blurred in front. The owner is one of them.",
 7: S[7].replace(HOME, ""),
}
for n, s in JOB.items():
    dest = HERE / f"h{n}_stone.png"
    if not dest.exists():
        body = {"model": "seedream-5-5", "prompt": LOOK + HOUSE + s + TAIL, "size": "16:9", "resolution": "2K", "n": 1, "image_urls": [uri("s1.png"), uri("h8.png")]}
        kit["run"](f"h{n}_stone", "/v1/images/generations", body, "images", dest, 200)
for n, s in S.items():
    dest = HERE / f"h{n}.png"
    if not dest.exists():
        body = {"model": "seedream-5-5", "prompt": LOOK + (MAN if n != 3 else "") + s + TAIL, "size": "16:9", "resolution": "2K", "n": 1}
        if n != 3:
            body["image_urls"] = ["data:image/png;base64," + base64.b64encode((HERE / "h8.png").read_bytes()).decode()]
        kit["run"](f"h{n}", "/v1/images/generations", body, "images", dest, 200)
bold = subprocess.check_output(["fc-match", "-f", "%{file}", "Inter:bold"]).decode()
big, small = ImageFont.truetype(bold, 48), ImageFont.truetype(bold, 34)
g, rng = 14, np.random.default_rng(1)
board = Image.new("RGB", (2560 + 3 * g, 2880 + 5 * g), "black")
for i in range(8):
    n = i + 1
    im = Image.open(HERE / (f"h{n}_stone.png" if n in JOB else f"h{n}.png")).convert("RGB").resize((1280, 720), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
    im = Image.fromarray(np.clip(np.asarray(im) + rng.normal(0, 4, (720, 1280, 1)), 0, 255).astype("uint8"))
    d = ImageDraw.Draw(im)
    d.text((28, 24), f"{n}  {'THEN' if n in (2, 3, 4) else 'NOW'}", font=small, fill="white", stroke_width=3, stroke_fill="black")
    if n == 8:
        d.multiline_text((640, 630), "It started with a free website.\nFree websites for all businesses.", font=big, fill="white", anchor="mm", align="center", stroke_width=3, stroke_fill="black")
    board.paste(im, (g + (i % 2) * (1280 + g), g + (i // 2) * (720 + g)))
board.save(HERE / "board.jpg", quality=92)
print("board done")
