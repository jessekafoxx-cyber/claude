"""python3 landscaper/make.py  -> 8-shot growth story on Seedream (paid, resumable), then the board."""
import base64, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
LOOK = "Candid frame from documentary video for a TV commercial, 16:9. "
TAIL = (" Ordinary real people, uneven skin, dirty worn work clothes. Natural available light, slight motion blur on whatever moves, "
        "mild video softness and noise, muted true color. Not a posed portrait, not stock photography. No logos, no watermark.")
MAN = "The same man as in the reference image: same face, same short dark hair and stubble. "
# order on the board: (file, then/now, uses reference, scene)
SHOTS = [
 (3, "THEN", False, "At a small kitchen table at night, a tired landscaper around 32 with short dark hair and stubble, in a faded grass-stained gray t-shirt, looks at his phone with a small surprised smile. The phone screen, turned toward camera and large, shows a simple website with a photo of a mowed lawn and a green button reading Get a Quote."),
 (2, "THEN", True, "Younger and alone, he pushes an old dented red lawn mower across a small overgrown front yard of a modest house, sweating, one beat-up pickup at the curb, harsh afternoon sun."),
 (4, "THEN", True, "Sitting in the driver seat of his old pickup with the door open, dirt on his hands, he reads a new message on his phone and breaks into a grin, mower in the truck bed behind."),
 (1, "NOW", True, "Seen from behind and slightly to the side, now a few years older in a dark work jacket, he walks across a gravel job site toward his three-person crew, a truck with an open equipment trailer and a half-finished house, low morning sun."),
 (5, "NOW", True, "A flatbed truck delivers a strapped pallet of stone pavers; he signs the delivery driver's clipboard while a crew member cuts the strap."),
 (6, "NOW", True, "With two crew members he lowers a heavy stone fountain bowl onto its base in a half-built backyard garden, all straining, one laughing."),
 (7, "NOW", True, "In a finished backyard with fresh sod and stone patio, he shakes hands with an older homeowner woman who is looking at the garden, not the camera."),
 (8, "NOW", True, "Evening backyard cookout under string lights: he raises a paper cup with his crew and their families around a picnic table, mid-laugh."),
]
kit["OUT"].mkdir(exist_ok=True)
ref = None
for n, era, use_ref, s in sorted(SHOTS, key=lambda x: x[2]):
    dest = HERE / f"s{n}.png"
    if use_ref and ref is None:
        ref = "data:image/png;base64," + base64.b64encode((HERE / "s3.png").read_bytes()).decode()
    if not dest.exists():
        body = {"model": "seedream-5-5", "prompt": LOOK + (MAN if use_ref else "") + s + TAIL, "size": "16:9", "resolution": "2K", "n": 1}
        if use_ref: body["image_urls"] = [ref]
        kit["run"](f"ls{n}", "/v1/images/generations", body, "images", dest, 200)
bold = subprocess.check_output(["fc-match", "-f", "%{file}", "Inter:bold"]).decode()
f, small = ImageFont.truetype(bold, 48), ImageFont.truetype(bold, 34)
order = sorted(SHOTS, key=lambda x: x[0])
g = 14
board = Image.new("RGB", (1280 * 2 + 3 * g, 4 * 720 + 5 * g), "black")
for i, (n, era, _, _) in enumerate(order):
    im = Image.open(HERE / f"s{n}.png").convert("RGB").resize((1280, 720), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.text((28, 24), f"{n}  {era}", font=small, fill="white", stroke_width=3, stroke_fill="black")
    if n == 8:
        d.multiline_text((640, 620), "It started with a free website.\nFree websites for all businesses.", font=f, fill="white", anchor="mm", align="center", stroke_width=3, stroke_fill="black")
    board.paste(im, (g + (i % 2) * (1280 + g), g + (i // 2) * (720 + g)))
board.save(HERE / "board.jpg", quality=92)
print("board done")
