"""Widescreen-crop the six plain-footage frames into one board with the end line. Free."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
font = subprocess.check_output(["fc-match", "-f", "%{file}", "Inter:black"]).decode()
ims = []
for i in range(1, 7):
    im = Image.open(HERE / f"real{i}.png").convert("RGB").resize((1280, 720))
    ims.append(im.crop((0, 92, 1280, 628)))
d = ImageDraw.Draw(ims[5])
d.text((640, 506), "Free websites for all businesses.", font=ImageFont.truetype(font, 40), fill="white", anchor="mm", stroke_width=2, stroke_fill="black")
g = 14
board = Image.new("RGB", (1280 + 2 * g, 6 * 536 + 7 * g), "black")
for i, im in enumerate(ims):
    board.paste(im, (g, g + i * (536 + g)))
board.save(HERE / "board_real.jpg", quality=92)
