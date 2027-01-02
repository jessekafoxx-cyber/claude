"""python3 landscaper2/make.py  -> three test shots filmed the way the Chase spot films people (paid, resumable)."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "run.py").read_text().rsplit("\nmain()", 1)[0]
kit = {"__file__": str(HERE.parent / "run.py"), "__name__": "kit"}
exec(src, kit)
LOOK = "Single paused frame of a real TV commercial shot on location with real working people, 16:9, long lens from a distance. "
TAIL = (" Nobody looks at or poses for the camera. Faces partly in shadow or turned away, soft focus on anything not in the focal plane, heavy foreground objects partly blocking the view, "
        "motion blur on moving arms, deep shadows, muted filmic color, mild video softness. No logos, no text, no watermark.")
OWNER = "The owner is a stocky man around 40 with a shaved head and short reddish beard in a worn navy fleece and jeans. "
SHOTS = {
 1: OWNER + "Low hard morning sun behind the crew, lens flare, cool shadows. At a muddy new-house job site he stands with three mismatched crew members around plans spread on a tailgate, all mid-conversation, a wrapped roll of landscape fabric large and blurred in the foreground.",
 2: "Bright overcast day in the backyard of an ordinary lived-in suburban family home: the house with siding, back door, windows and a small deck fills the background, a wooden fence and a garden hose beside it. Three landscapers of different ages and builds in dusty caps and dark work layers heave a heavy stone fountain bowl onto its pedestal on the torn-up lawn, heads down, faces half hidden by cap brims, seen from low and to the side, a wheelbarrow blurred in front. No greenhouse.",
 3: OWNER + "Warm night celebration on a patio with strings of small bulbs. Close side view of him mid-toast, glass raised, mouth open talking to someone off frame, a dark blurred shoulder filling one edge, guests soft and glowing behind, grainy low light.",
}
kit["OUT"].mkdir(exist_ok=True)
for n, s in SHOTS.items():
    dest = HERE / f"s{n}.png"
    if not dest.exists():
        kit["run"](f"lt{n}", "/v1/images/generations", {"model": "seedream-5-5", "prompt": LOOK + s + TAIL, "size": "16:9", "resolution": "2K", "n": 1}, "images", dest, 180)
