"""python3 shopify_remake/shots.py  -> eight widescreen frames, resumable like run.py (paid)."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
LOOK = ("Live-action frame from a real national TV commercial about small business owners, 16:9, shot on location with real people. "
        "Lit by the lamps, windows and ceiling lights that are actually in the room. Natural skin, ordinary faces, true-to-life color with a gentle film grade, "
        "slight footage softness. Lived-in, cluttered real space. Nobody looks at the camera. Hands simple and clearly visible. No text, no logos, no brand names. ")
SHOTS = [
 "A candle maker, a lanky man around 30 in a knit beanie and glasses, side profile, leaning over his crowded workbench late in the evening, trimming a wick, beside a warm glowing table lamp, shelves of jars behind in a teal-walled workshop.",
 "Over the shoulder of that candle maker in a beanie: an open laptop on the workbench showing a simple website with large photos of candles, his hand on the trackpad, jars and tools around, evening.",
 "Wide shot of a cozy cluttered living room studio: two sisters around 25 sit close on a pink couch sharing one laptop, handmade ceramic mugs on shelves and the coffee table, window light.",
 "A woman around 35 in a red tank top and jeans holds up a freshly printed plain t-shirt with a simple flower design in a bright garage print shop, smiling a little at it, cardboard boxes, sun through the open door.",
 "Close shot of an older man's hands holding a phone that shows a product page with a photo of a wooden chair, with the restored wooden chair itself soft behind, in his furniture repair shop.",
 "A chocolate maker, a woman around 40 in a blue work shirt, patterned headscarf and white gloves, places chocolate bars in plain paper wrappers into rows at a steel table, coworkers busy behind her.",
 "A young man with curly hair carries a tall stack of cardboard boxes across a warehouse floor past a white painted wall, mid-stride, full body, side view.",
 "The candle maker, a lanky man around 30 in a knit beanie and glasses, stands in his teal-walled workshop at night holding a packed cardboard box, looking down at his open laptop with a pleased half smile, lamps glowing on shelves, open darker space on the left side of the frame.",
]
kit["OUT"].mkdir(exist_ok=True)
for i, s in enumerate(SHOTS, 1):
    dest = HERE / f"shot{i}.png"
    if not dest.exists():
        kit["run"](f"shot{i}", "/v1/images/generations", {"model": "muse-image-2-ext", "prompt": LOOK + s, "aspect_ratio": "16:9", "resolution": "2K", "n": 1}, "images", dest, 600)
