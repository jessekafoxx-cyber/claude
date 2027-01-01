#!/usr/bin/env python3
"""python3 run.py photo  -> makes the store photo in refs/
   python3 run.py board  -> makes the storyboard sheet in storyboard/
   python3 run.py clip1  -> renders the 7s Muse clip to output/
Needs APIMART_API_KEY set in your terminal. No packages to install."""
import base64, json, os, sys, time, urllib.error, urllib.request, uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
REFS, OUT, STATE = HERE / "refs", HERE / "output", HERE / "tasks.json"
API = os.environ.get("APIMART_BASE", "https://api.apimart.ai")

def api(path, body=None, idem=None):
    h = {"Authorization": "Bearer " + os.environ["APIMART_API_KEY"], "Content-Type": "application/json", "User-Agent": "muse-kit/1.0"}
    if idem: h["Idempotency-Key"] = idem
    req = urllib.request.Request(API + path, json.dumps(body).encode() if body else None, h)
    try:
        with urllib.request.urlopen(req, timeout=180) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"API Mart error {e.code}: {e.read().decode(errors='replace')[:600]}")

def load(): return json.loads(STATE.read_text()) if STATE.exists() else {}
def save(s): STATE.write_text(json.dumps(s, indent=2))

def run(name, path, body, kind, dest, limit):
    """Submit once, remember the task, wait, download. Rerunning resumes instead of paying twice."""
    s = load(); t = s.setdefault(name, {"key": str(uuid.uuid4())}); save(s)
    if "task" not in t:
        t["task"] = api(path, body, t["key"])["data"][0]["task_id"]; save(s)
    print(f"{name}: task {t['task']}", flush=True)
    end = time.time() + limit
    while time.time() < end:
        d = api("/v1/tasks/" + t["task"])["data"]
        if d["status"] == "completed":
            url = d["result"][kind][0]["url"]
            url = url[0] if isinstance(url, list) else url
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=300) as r: dest.write_bytes(r.read())
            s.pop(name); save(s); print("  saved", dest.relative_to(HERE), flush=True); return
        if d["status"] == "failed":
            s.pop(name); save(s)
            sys.exit(f"{name} failed: {(d.get('error') or {}).get('message', 'no reason given')}")
        time.sleep(float(os.environ.get("POLL", 8)))
    sys.exit(f"{name} is still running. Run the same command again to pick it up.")

def ref(n):
    f = sorted(p for p in REFS.glob(f"Image{n}_*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"))
    if len(f) != 1: sys.exit(f"Need exactly one Image{n}_ file in refs/, found {len(f)}." + " Run: python3 run.py photo")
    b = f[0].read_bytes()
    mime = "png" if b[:4] == b"\x89PNG" else "webp" if b[8:12] == b"WEBP" else "jpeg"
    return f"data:image/{mime};base64," + base64.b64encode(b).decode()

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd not in ("photo", "clip1", "board"): sys.exit(__doc__)
    if not os.environ.get("APIMART_API_KEY"): sys.exit("Set APIMART_API_KEY in your terminal first.")
    OUT.mkdir(exist_ok=True); REFS.mkdir(exist_ok=True)
    if cmd == "photo":
        if list(REFS.glob("Image1_*")): sys.exit("Image1 is already in refs/. Delete it to make a new one.")
        run("photo", "/v1/images/generations", {"model": "muse-image-2-ext", "prompt": (HERE / "photo_prompt.txt").read_text().strip(), "aspect_ratio": "9:16", "resolution": "2K", "n": 1}, "images", REFS / "Image1_store.png", 600)
    elif cmd == "board":
        run("board", "/v1/images/generations", {"model": "muse-image-2-ext", "prompt": (HERE / "storyboard" / "board_prompt.txt").read_text().strip(), "aspect_ratio": "3:4", "resolution": "2K", "n": 1}, "images", HERE / "storyboard" / "board.png", 600)
    else:
        body = {"model": "muse-video-2-ext", "prompt": (HERE / "clip1_prompt.txt").read_text().strip(), "image_urls": [ref(1)],
                "generation_type": "reference", "aspect_ratio": "9:16", "duration": 7, "resolution": "720p", "n": 1}
        run("clip1", "/v1/videos/generations", body, "videos", OUT / time.strftime("clip1_%Y%m%d_%H%M%S.mp4"), 1800)

main()
