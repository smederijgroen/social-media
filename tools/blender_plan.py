# Maakt de render-matrix voor Blender-reels: elke reeks in stukken van 'chunk' beelden.
import json, os, glob
parts = []
for f in sorted(glob.glob("jobs/blender-*.json")):
    j = json.load(open(f))
    if j.get("type") != "blender" or os.path.exists(f"output/{j['id']}-reel.mp4"):
        continue
    r = j["render"]; ch = int(r.get("chunk", 9))
    for s in r["seqs"]:
        n = int(s["frames"])
        for a in range(1, n + 1, ch):
            b = min(n, a + ch - 1)
            parts.append({"id": j["id"], "key": f"p{len(parts)}", "script": r["script"], "shot": s["shot"],
                          "glas": s.get("glas", "helder"), "profiel": s.get("profiel", "zwart"), "frames": f"{a}-{b}", "res": r.get("res", "1080 1090"),
                          "samples": r.get("samples", 40)})
print("matrix=" + json.dumps(parts))
print("any=" + ("true" if parts else "false"))
