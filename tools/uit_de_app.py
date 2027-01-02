#!/usr/bin/env python3
"""Haalt posts op die in Riddersoft OS als voorstel zijn klaargezet en keurt ze met controle.py.

Gebruik: python3 tools/uit_de_app.py [--gepland /tmp/gepland.json] [--uit planning/uit-de-app-make.json]
Een voorstel is een open pull request op een tak maker/... van de eigenaar. Dit script plaatst zelf niets en voegt niets samen.
planning/uit-de-app.json is de schakelaar. Staat hij uit, dan is het een proef: wel keuren en tonen, niets wegschrijven.
Staat hij aan, dan komen alleen goedgekeurde posts van merken die aan staan met status akkoord in het bestand van --uit.
De planningronde plant die in zoals de andere posts. Een sleutel die al bekend is, komt er nooit een tweede keer in.
"""
import argparse, base64, datetime as dt, json, os, pathlib, re, subprocess, sys
from zoneinfo import ZoneInfo
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import controle

ROOT, REPO, EIGENAAR = controle.ROOT, "smederijgroen/social-media", "smederijgroen"
NAAM = r"maker-[a-z0-9-]{1,60}"
VELDEN = {"datum", "merk", "media_url", "alt", "status", "sleutel", "kanaal", "doel", "titel", "tekst", "eerste_reactie", "bron", "link"}


def gh(pad):
    r = subprocess.run(["gh", "api", f"repos/{REPO}/{pad}"], capture_output=True, text=True, timeout=60)
    if r.returncode: raise OSError("GitHub is niet bereikbaar")
    return json.loads(r.stdout)


def lees_voorstel(pr):
    """Eén pull request naar één post, of een ValueError met de reden. Alles wat afwijkt van wat de app maakt, valt af."""
    tak, kop = pr["head"]["ref"], pr["head"]["sha"]
    if not re.fullmatch("maker/" + NAAM, tak): return None
    if (pr["head"].get("repo") or {}).get("full_name") != REPO or pr["user"]["login"] != EIGENAAR: raise ValueError("niet door de eigenaar klaargezet")
    naam, bestanden = tak[6:], gh(f"pulls/{pr['number']}/files?per_page=10")
    paden = {b["filename"]: b for b in bestanden}
    plan = next((p for p in paden if re.fullmatch(r"planning/\d{4}-\d\d-\d\d-" + re.escape(naam) + r"\.json", p)), None)
    beeld = next((p for p in paden if re.fullmatch("output/" + re.escape(naam) + r"\.(pdf|jpg|mp4)", p)), None)
    if not plan or not beeld or len(paden) != 3 or any(b["status"] != "added" for b in bestanden) or f"riddersoft/concepten/{plan[9:-5]}.md" not in paden:
        raise ValueError("andere bestanden dan de app maakt")
    posts = json.loads(base64.b64decode(gh(f"contents/{plan}?ref={kop}")["content"]))
    if not isinstance(posts, list) or len(posts) != 1 or not isinstance(posts[0], dict) or set(posts[0]) - VELDEN or not all(isinstance(v, str) for v in posts[0].values()):
        raise ValueError("onbekende inhoud")
    post = posts[0]
    if post.get("status") != "concept": raise ValueError("status is geen concept")
    if post.get("datum") != plan[9:19]: raise ValueError("datum klopt niet met de bestandsnaam")
    if post.get("media_url") != f"https://raw.githubusercontent.com/{REPO}/main/{beeld}": raise ValueError("beeld hoort niet bij dit voorstel")
    # De vaste commit, zodat het beeld ook zonder samenvoegen bereikbaar is en daarna niet meer kan veranderen.
    return {**post, "media_url": f"https://raw.githubusercontent.com/{REPO}/{kop}/{beeld}"}


def voorstellen():
    goed, fout = [], []
    for pr in gh("pulls?state=open&base=main&per_page=100"):
        try: post = lees_voorstel(pr)
        except (ValueError, KeyError, TypeError) as e: fout.append((f"#{pr['number']}", str(e) or type(e).__name__)); continue
        if post: goed.append(post)
    return goed, fout


def bekend(uit, gepland):
    anderen = []
    for f in sorted((ROOT / "planning").glob("*-make.json")):
        if f.resolve() != uit.resolve(): anderen += json.loads(f.read_text())
    eerder = json.loads(uit.read_text()) if uit.exists() else []
    return anderen + gepland, eerder


def ronde(posts, schakelaar, anderen, eerder, vandaag):
    """Geeft (nieuw, regels). Nieuw is wat erbij mag; regels vertelt per post wat er gebeurde."""
    nieuw, regels = [], []
    for p in posts:
        if any(a.get("sleutel") == p.get("sleutel") for a in eerder): regels.append(f"al klaar   {p['sleutel']}"); continue
        try: fout = controle.keur(p, anderen + eerder + nieuw, vandaag)
        except Exception as e: fout = [f"controle liep vast ({type(e).__name__})"]  # twijfel is afkeuren
        if fout: regels.append(f"AFGEKEURD  {p.get('sleutel')}: " + "; ".join(fout)); continue
        if schakelaar.get("aan") is not True: regels.append(f"proef goed {p['sleutel']} (schakelaar staat uit)"); continue
        if schakelaar.get("merken", {}).get(p["merk"]) is not True: regels.append(f"proef goed {p['sleutel']} ({p['merk']} staat uit)"); continue
        nieuw.append({**p, "status": "akkoord"}); regels.append(f"klaargezet {p['sleutel']} voor {p['datum']}")
    return nieuw, regels


def main():
    a = argparse.ArgumentParser(); a.add_argument("--gepland"); a.add_argument("--uit", default=str(ROOT / "planning/uit-de-app-make.json")); k = a.parse_args()
    uit = pathlib.Path(k.uit); schakelaar = json.loads((ROOT / "planning/uit-de-app.json").read_text())
    if schakelaar.get("aan") is True and not k.gepland: sys.exit("Geef met --gepland mee wat er al is ingepland. Er is niets klaargezet.")
    anderen, eerder = bekend(uit, json.loads(pathlib.Path(k.gepland).read_text()) if k.gepland else [])
    posts, fout = voorstellen()
    nieuw, regels = ronde(posts, schakelaar, anderen, eerder, dt.datetime.now(ZoneInfo("Europe/Amsterdam")).date())
    print("\n".join([f"AFGEKEURD  {n}: {w}" for n, w in fout] + regels) or "geen voorstellen uit de app")
    if nieuw:
        tijdelijk = uit.with_suffix(".nieuw"); tijdelijk.write_text(json.dumps(eerder + nieuw, ensure_ascii=False, indent=1) + "\n"); os.replace(tijdelijk, uit)
    print(f"{len(nieuw)} klaargezet")


if __name__ == "__main__": main()
