"""python3 frame_test/make.py FRAME.png  -> one test from a real frame with the actor blanked (paid, resumable)."""
import base64, io, sys
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
dest = HERE / "test1.png"
if not dest.exists():
    im = Image.open(sys.argv[1]).convert("RGB")
    d = ImageDraw.Draw(im)
    d.polygon([(190,140),(240,130),(300,95),(310,40),(390,35),(405,115),(520,190),(525,260),(490,300),(485,360),(300,360),(300,270),(215,200),(190,185)], fill=(128,128,128))
    d.rectangle([470,300,640,360], fill=(128,128,128))  # site watermark
    buf = io.BytesIO(); im.save(buf, "PNG")
    PROMPT = ("Use the reference only for camera position, lens, framing, soft window light, muted color and film softness. Replace the flat gray areas completely. "
      "Same kind of plain worn cafe, but seated at that table in that spot is a new person: a woman coffee shop owner around 55 with short graying hair, reading glasses on a cord, "
      "a faded olive sweatshirt and canvas apron, leaning forward, both hands raised mid-gesture as she explains something with feeling to someone off camera, eyes on them, hands slightly motion blurred. "
      "It must look like a paused frame of real filmed footage. No text, no logos, no watermark.")
    body = {"model": "muse-image-2-ext", "prompt": PROMPT, "image_urls": ["data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()], "aspect_ratio": "16:9", "resolution": "2K", "n": 1}
    kit["OUT"].mkdir(exist_ok=True)
    kit["run"]("frametest1", "/v1/images/generations", body, "images", dest, 500)
