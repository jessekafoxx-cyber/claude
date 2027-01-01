"""python3 seedream_board/make.py  -> shots 2-6 on Seedream (paid, resumable), then the board."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
LOOK = "Candid frame from documentary video for a TV commercial, 16:9. "
TAIL = (" Ordinary real people, no makeup, uneven skin, worn everyday clothes. Flat window daylight, one side in shadow, slight motion blur on whatever moves, "
        "mild video softness and noise, muted true color. Not a posed portrait, not stock photography. No text, no logos.")
SHOTS = {
 2: "Medium close-up of a heavyset barber around 55 in a plain black t-shirt, talking to someone just off camera with a half grin, caught mid-word, shot past the blurred shoulder of the person in his chair, worn barbershop behind him.",
 3: "Medium-wide shot of three community food pantry volunteers standing unevenly outside their glass storefront door on a cloudy day: an older man laughing hard, a short woman with arms crossed smiling, a lanky young man glancing sideways at them.",
 4: "Medium close-up of the real owner of a small bakery, a woman around 40 in a stained t-shirt with hair tied back, sliding a loaf into a brown paper bag while laughing and talking to someone off camera.",
 5: "Over the shoulder of a bike repair shop owner holding a scratched phone, its screen clearly showing a simple website with a photo of a bicycle and one button, plain workbench and bike wheels behind.",
 6: "Straight-on medium-wide shot of a family who run a tiny stationery and book shop, dad, mom with glasses and two kids behind their worn counter, looking up at the camera with small relaxed smiles, caught a moment before they settle.",
}
kit["OUT"].mkdir(exist_ok=True)
for n, s in SHOTS.items():
    dest = HERE / f"s{n}.png"
    if not dest.exists():
        kit["run"](f"sd{n}", "/v1/images/generations", {"model": "seedream-5-5", "prompt": LOOK + s + TAIL, "size": "16:9", "resolution": "2K", "n": 1}, "images", dest, 170)
font = subprocess.check_output(["fc-match", "-f", "%{file}", "Inter:bold"]).decode()
ims = [Image.open(HERE / f"s{i}.png").convert("RGB").resize((1280, 720), Image.LANCZOS) for i in range(1, 7)]
ImageDraw.Draw(ims[5]).text((640, 672), "Free websites for all businesses.", font=ImageFont.truetype(font, 46), fill="white", anchor="mm", stroke_width=2, stroke_fill="black")
g = 14
board = Image.new("RGB", (1280 + 2 * g, 6 * 720 + 7 * g), "black")
for i, im in enumerate(ims):
    board.paste(im, (g, g + i * (720 + g)))
board.save(HERE / "board.jpg", quality=92)
