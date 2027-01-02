#!/usr/bin/env python3
"""Controle vóór plaatsing. Alleen wat hier slaagt mag zonder akkoord van Laurens worden ingepland.

Gebruik: python3 tools/controle.py planning/2027-01-15.json --goed planning/2027-01-15-make.json [--gepland /tmp/gepland.json]
Invoer: lijst met posts in de vorm van planning/*-make.json. kanaal is google, linkedin_foto, linkedin_video, linkedin_document,
instagram_feed, instagram_verhaal, facebook of tiktok. Extra velden: bron (pagina waar een prijs of cijfer op staat).
--gepland: wat al in het CMS, Make of Windsor staat (zelfde velden, minstens datum, merk, kanaal; tekst en media_url als je ze hebt).
--goed: schrijft de goedgekeurde posts met status akkoord. Afgekeurde posts komen er niet in. Code 1 als er iets is afgekeurd.
"""
import argparse, datetime as dt, difflib, glob, html, io, json, os, pathlib, re, subprocess, sys, tempfile, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
G = "accounts/103921094004008514310/locations/"
# Per merk het juiste account per kanaal. Een ander account wordt geweigerd.
MERKEN = {
    "Deuren van Staal": {"google": G + "8343567733420254639", "linkedin": "urn:li:organization:110471990", "instagram": "17841466410591774", "facebook": "111919200981687", "tiktok": "6aecefb6ac11aa97f79b1dcc", "site": "deurenvanstaal.com"},
    "Smederij Papendrecht": {"google": G + "18284934931465401891", "linkedin": "urn:li:organization:110473011", "instagram": "17841419064679287", "facebook": "1465280910464569", "site": "smederijpapendrecht.nl"},
    "RidderSoft": {"google": G + "5967151594779911551", "linkedin": "urn:li:organization:147119137", "instagram": "17841438912096473", "facebook": "1529995883535937", "site": "riddersoft.nl"},
    "Noël & Co": {"google": G + "1349630232071088869", "linkedin": "urn:li:organization:147040054", "instagram": "17841459490317907", "facebook": "1486152051246768", "site": "noelenco.nl"},
}
KANALEN = {"google", "linkedin_foto", "linkedin_video", "linkedin_document", "instagram_feed", "instagram_verhaal", "facebook", "tiktok"}
MAX_TEKST = {"google": 1500, "linkedin": 3000, "instagram": 2200, "facebook": 5000, "tiktok": 2200}
MAX_TAGS = {"google": 0, "linkedin": 3, "instagram": 5, "facebook": 5, "tiktok": 4}
MEDIA = ("https://raw.githubusercontent.com/smederijgroen/social-media/", "https://noelenco.nl/social/", "https://riddersoft.nl/", "https://smederijpapendrecht.nl/", "https://deurenvanstaal.com/")
# Nooit noemen of tonen. Hair Invasion en PG Auto's: regel van Laurens. De rest: vaste taalregels van de merken.
VERBODEN = [(r"hair\s*invasion", "Hair Invasion mag nergens in"), (r"\bpg\s*auto", "PG Auto's is geen klant"), (r"smederij groen", "de naam Smederij Groen wordt niet gebruikt"),
            (r"lamellen", "vlakverdelingen heten roedes"), (r"thermisch onderbroken|ge[iï]soleerd", "geen claim over isolatie"), (r"slot02d", "Slot02d wordt nooit gepubliceerd"),
            (r"\b(de beste|goedkoopste|nummer 1|nummer één|gegarandeerd|100%)", "claim die niet te bewijzen is")]
BRANCHES = r"\b(kapsalons?|kappers?|metaalbedrij\w+|bouwbedrij\w+|standbouw\w*|glaszetters?|autobedrij\w+|garagebedrij\w+|maakbedrij\w+)\b"


def haal(url, maximum=80_000_000):
    lokaal = re.match(r"https://raw\.githubusercontent\.com/smederijgroen/social-media/[^/]+/(.+)$", url)
    if lokaal:  # staat het bestand in deze kopie, dan is dat hetzelfde bestand en scheelt het ophalen
        p = (ROOT / urllib.parse.unquote(lokaal[1])).resolve()
        if ROOT in p.parents and p.is_file():
            return p.read_bytes()
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as r:
        d = r.read(maximum + 1)
    if len(d) > maximum:
        raise ValueError("bestand is te groot")
    return d


def leeg_beeld(im):
    """Wit, zwart of effen: bijna geen verschil in helderheid, of bijna alles uiterst licht of donker."""
    from PIL import ImageStat
    g = im.convert("L").resize((160, 160))
    h = g.histogram()
    return ImageStat.Stat(g).stddev[0] < 8 or sum(h[250:]) / 25600 > .97 or sum(h[:6]) / 25600 > .97


def keur_media(p, soort):
    from PIL import Image
    url, kanaal = p.get("media_url") or "", p["kanaal"]
    if not url.startswith(MEDIA):
        return ["beeld komt niet uit onze eigen opslag"]
    pad = urllib.parse.urlparse(url).path.lower()
    try:
        d = haal(url)
    except Exception as e:
        return [f"beeld is niet op te halen ({type(e).__name__})"]
    fout = []
    if pad.endswith(".pdf"):
        if kanaal != "linkedin_document": fout.append("een pdf kan alleen op LinkedIn als document")
        return fout + ([] if d.startswith(b"%PDF") and len(d) > 20_000 else ["pdf is leeg of kapot"])
    if pad.endswith((".mp4", ".mov")):
        if kanaal in ("google", "linkedin_foto", "linkedin_document"): return ["dit kanaal kan hier geen video plaatsen"]
        with tempfile.TemporaryDirectory() as t:
            f = os.path.join(t, "v.mp4"); open(f, "wb").write(d)
            r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", f], capture_output=True, text=True)
            try:
                j = json.loads(r.stdout); s = j["streams"][0]; duur = float(j["format"]["duration"])
            except Exception:
                return ["video is niet af te spelen"]
            if not 3 <= duur <= (60 if kanaal == "instagram_verhaal" else 180): fout.append(f"video duurt {duur:.0f} seconden")
            if kanaal in ("instagram_verhaal", "tiktok") and s["height"] <= s["width"]: fout.append("video moet staand zijn")
            for naam, op in (("begin", 0), ("midden", duur / 2)):
                b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(op), "-i", f, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
                if not b or leeg_beeld(Image.open(io.BytesIO(b))): fout.append(f"video is zwart, wit of leeg aan het {naam}" if naam == "begin" else "video is zwart, wit of leeg in het midden")
        return fout
    if kanaal == "linkedin_video": return ["er is een video nodig"]
    if kanaal == "linkedin_document": return ["er is een pdf nodig"]
    try:
        im = Image.open(io.BytesIO(d)); im.load()
    except Exception:
        return ["beeld is kapot"]
    b, h = im.size
    if im.format not in ("JPEG", "PNG"): fout.append(f"beeld is {im.format}, gebruik jpg of png")
    if min(b, h) < 600: fout.append(f"beeld is te klein ({b}x{h})")
    if leeg_beeld(im): fout.append("beeld is wit, zwart of leeg")
    if kanaal == "instagram_feed" and not .74 <= b / h <= 1.92: fout.append(f"verkeerde verhouding voor Instagram ({b}x{h})")
    if kanaal == "instagram_verhaal" and not .5 <= b / h <= .63: fout.append(f"een verhaal is staand, 1080x1920 ({b}x{h})")
    return fout


def bedragen(t):
    r = re.findall(r"(?:€|eur(?:o)?)\s*(\d[\d.]*(?:,\d+)?)|(\d[\d.]*(?:,\d+)?)(?:,-)?\s*(?:€|euro\b)", t, re.I)
    return {re.sub(r",(00|-)$", "", (a or b)).replace(".", "") for a, b in r}


def keur_prijs(p, tekst, site):
    b = bedragen(tekst)
    if not b: return []
    bron = p.get("bron") or ""
    host = (urllib.parse.urlparse(bron).hostname or "").removeprefix("www.")
    if not bron.startswith("https://") or host != site: return [f"prijs zonder bron op {site}"]
    try:
        pagina = html.unescape(re.sub(r"<[^>]+>", " ", haal(bron).decode("utf8", "replace")))
    except Exception as e:
        return [f"bron van de prijs is niet op te halen ({type(e).__name__})"]
    weg = b - bedragen(pagina)
    return [f"prijs {', '.join(sorted(weg))} staat niet op de bronpagina"] if weg else []


def kaal(t): return re.sub(r"\W+", " ", re.sub(r"#\w+", "", t or "").lower()).strip()
def groep(k): return k if k.startswith("instagram") else k.split("_")[0]


def keur_dubbel(p, anderen):
    fout, dag = [], dt.date.fromisoformat(p["datum"])
    for a in anderen:
        if a.get("merk") != p["merk"] or groep(a.get("kanaal", "")) != groep(p["kanaal"]) or a.get("status") == "ingetrokken": continue
        if p.get("sleutel") and a.get("sleutel") == p["sleutel"]: fout.append("sleutel bestaat al"); continue
        if a.get("datum") == p["datum"]: fout.append("er staat die dag al een post op dit kanaal"); continue
        try: ver = abs((dt.date.fromisoformat(a["datum"][:10]) - dag).days)
        except Exception: ver = 0
        if ver > 90: continue
        if a.get("media_url") and a["media_url"].rsplit("/", 1)[-1] == (p.get("media_url") or "").rsplit("/", 1)[-1]: fout.append(f"zelfde beeld als op {a.get('datum')}")
        elif len(kaal(a.get("tekst"))) > 30 and difflib.SequenceMatcher(None, kaal(a["tekst"]), kaal(p.get("tekst")), autojunk=False).ratio() > .8: fout.append(f"bijna dezelfde tekst als op {a.get('datum')}")
    return list(dict.fromkeys(fout))


def keur(p, anderen, vandaag):
    merk, kanaal, tekst = MERKEN.get(p.get("merk")), p.get("kanaal"), p.get("tekst") or ""
    if not merk: return ["onbekend merk"]
    if kanaal not in KANALEN: return ["onbekend kanaal"]
    try: dag = dt.date.fromisoformat(p.get("datum") or "")
    except ValueError: return ["datum klopt niet"]
    fout, soort, alles = [], kanaal.split("_")[0], " ".join(str(p.get(v) or "") for v in ("tekst", "alt", "titel", "eerste_reactie", "media_url"))
    if p.get("doel") != merk.get(soort): fout.append("account hoort niet bij dit merk en kanaal")
    if dag.weekday() == 6: fout.append("zondag wordt niets geplaatst")
    if dag < vandaag: fout.append("datum is voorbij")
    if not p.get("sleutel"): fout.append("sleutel ontbreekt")
    if not (p.get("alt") or "").strip(): fout.append("omschrijving van het beeld ontbreekt")
    if kanaal != "instagram_verhaal":
        if len(tekst.strip()) < 15: fout.append("tekst ontbreekt")
        if len(tekst) > MAX_TEKST[soort]: fout.append("tekst is te lang")
    if re.search(r"[–—]", alles): fout.append("gedachtestreepje in de tekst")
    if re.search(r"\b(TODO|lorem|xxx|undefined|null|nan)\b|\{\{|\[(?:naam|plaats|link)", alles, re.I): fout.append("invultekst is blijven staan")
    for patroon, waarom in VERBODEN:
        if re.search(patroon, alles, re.I): fout.append(waarom)
    if re.search(r"[\w.+-]+@[\w-]+\.\w|(?:\+31|\b0)[\s-]?6[\s-]?\d{2}[\s-]?\d{2}", alles): fout.append("e-mailadres of mobiel nummer in de tekst")
    if re.search(r"\b(familie|meneer|mevrouw|dhr\.?|mevr\.?)\s+[A-Z]", alles): fout.append("naam van een klant in de tekst")
    if p["merk"] == "RidderSoft":
        if re.search(BRANCHES, alles, re.I): fout.append("RidderSoft noemt geen branches")
        if re.search(r"(?<![/.@#\w])(riddersoft|Riddersoft)(?!\.nl|\w)", tekst): fout.append("schrijf RidderSoft met hoofdletter R en S")
    if len(re.findall(r"#\w+", tekst)) > MAX_TAGS[soort]: fout.append(f"te veel hashtags (hooguit {MAX_TAGS[soort]})")
    if soort == "linkedin":
        if re.search(r"https?://|www\.", tekst): fout.append("link hoort in de eerste reactie")
        if "https://" not in (p.get("eerste_reactie") or ""): fout.append("eerste reactie met link ontbreekt")
        if re.search(r"[()*_@\[\]{}<>|~\\]", tekst): fout.append("teken dat LinkedIn niet goed toont")
        if "?" not in tekst: fout.append("vraag ontbreekt")
    for veld in (p.get("link"), *re.findall(r"https://[^\s)]+", p.get("eerste_reactie") or "")):
        if not veld: continue
        host = (urllib.parse.urlparse(veld).hostname or "").removeprefix("www.")
        if host != merk["site"]: fout.append("link gaat niet naar de eigen site"); continue
        try: haal(veld)
        except Exception as e: fout.append(f"link werkt niet ({getattr(e, 'code', type(e).__name__)})")
    return fout + keur_prijs(p, tekst + " " + (p.get("eerste_reactie") or ""), merk["site"]) + keur_media(p, soort) + keur_dubbel(p, anderen)


def main():
    a = argparse.ArgumentParser(); a.add_argument("posts"); a.add_argument("--goed"); a.add_argument("--gepland"); k = a.parse_args()
    posts = json.load(open(k.posts)); uit = {os.path.abspath(k.posts), os.path.abspath(k.goed or k.posts)}
    if not isinstance(posts, list) or not all(isinstance(p, dict) for p in posts): sys.exit("Het bestand is geen lijst met posts.")
    anderen = [p for f in glob.glob(str(ROOT / "planning/*-make.json")) if os.path.abspath(f) not in uit for p in json.load(open(f))]
    if k.gepland: anderen += json.load(open(k.gepland))
    vandaag, goed, mis = dt.datetime.now(ZoneInfo("Europe/Amsterdam")).date(), [], 0
    for p in posts:
        try: fout = keur(p, anderen + goed, vandaag)
        except Exception as e: fout = [f"controle liep vast ({type(e).__name__}: {e})"]  # twijfel is afkeuren
        naam = p.get("sleutel") or f"{p.get('datum')} {p.get('merk')} {p.get('kanaal')}"
        if fout: mis += 1; print(f"AFGEKEURD  {naam}: " + "; ".join(fout))
        else: goed.append({**p, "status": "akkoord"}); print(f"goed       {naam}")
    if k.goed: json.dump(goed, open(k.goed, "w"), ensure_ascii=False, indent=1)
    print(f"{len(goed)} goed, {mis} afgekeurd"); sys.exit(1 if mis else 0)


if __name__ == "__main__": main()
