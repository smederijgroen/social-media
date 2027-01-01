"""Test voor controle.py: python3 tools/test_controle.py. Haalt niets van internet."""
import datetime as dt, pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import controle as c
from PIL import Image

vandaag, echt = dt.date(2027, 1, 2), "https://raw.githubusercontent.com/smederijgroen/social-media/main/output/dvs-raster-teraar-post.jpg"
beelden = {}
c_haal = c.haal
def haal(url, *_):
    if url in beelden: return beelden[url]
    if url.startswith(c.MEDIA[0]): return c_haal(url)
    if url == "https://deurenvanstaal.com/weg": raise OSError
    return "Vanaf <b>€ 1.250</b>".encode()
c.haal = haal
def beeld(naam, kleur, maat=(1080, 1350)):
    import io; b = io.BytesIO(); Image.new("RGB", maat, kleur).save(b, "JPEG"); u = c.MEDIA[0] + "main/output/" + naam; beelden[u] = b.getvalue(); return u
basis = dict(datum="2027-01-20", merk="Deuren van Staal", kanaal="linkedin_foto", doel="urn:li:organization:110471990", sleutel="t", alt="Stalen deur", media_url=echt,
             tekst="Een deur die licht doorlaat.\n\nWaar kiest u voor?\n\n#staal", eerste_reactie="Meer: https://deurenvanstaal.com")
def fout(anderen=(), **w): return "; ".join(c.keur({**basis, **w}, list(anderen), vandaag))
assert fout() == "", fout()
for verwacht, w in {
    "account hoort niet": dict(doel="urn:li:organization:110473011"), "zondag": dict(datum="2027-01-17"), "voorbij": dict(datum="2027-01-01"),
    "onbekend merk": dict(merk="Hair Invasion"), "Hair Invasion": dict(alt="Website van Hair Invasion"), "gedachtestreepje": dict(tekst="Staal — mooi materiaal, toch?"),
    "zonder bron": dict(tekst="Vanaf € 1.250, wat vindt u?"), "staat niet op de bronpagina": dict(tekst="Vanaf € 999, wat vindt u?", bron="https://deurenvanstaal.com/x"),
    "link werkt niet": dict(eerste_reactie="Meer: https://deurenvanstaal.com/weg"), "eigen site": dict(eerste_reactie="Meer: https://voorbeeld.nl"), "vraag ontbreekt": dict(tekst="Een deur die licht doorlaat."),
    "wit, zwart of leeg": dict(media_url=beeld("wit.jpg", "white")), "te klein": dict(media_url=beeld("klein.jpg", "red", (300, 300))), "eigen opslag": dict(media_url="https://voorbeeld.nl/a.jpg"),
    "naam van een klant": dict(tekst="Gemaakt voor familie Jansen. Mooi toch?"), "video nodig": dict(kanaal="linkedin_video"), "niet op te halen": dict(media_url="https://raw.githubusercontent.com/smederijgroen/social-media/main/output/bestaat-niet.jpg"),
}.items():
    if verwacht == "niet op te halen": c.haal = lambda u, *_: (_ for _ in ()).throw(OSError()) if "bestaat-niet" in u else haal(u)
    r = fout(**w); assert verwacht in r, (verwacht, r)
c.haal = haal
assert fout(tekst="Vanaf € 1.250,00, wat vindt u?", bron="https://deurenvanstaal.com/x") == ""
ander = {**basis, "sleutel": "a", "datum": "2027-01-18"}
assert "zelfde beeld" in fout([ander]); assert "bijna dezelfde" in fout([{**ander, "media_url": "x/y.jpg"}])
assert "al een post" in fout([{"datum": "2027-01-20", "merk": "Deuren van Staal", "kanaal": "linkedin_video"}])
assert fout([{**ander, "merk": "Smederij Papendrecht"}, {**ander, "kanaal": "google"}]) == ""
r = dict(merk="RidderSoft", doel="urn:li:organization:147119137", eerste_reactie="Meer: https://riddersoft.nl")
assert fout(**r, tekst="RidderSoft maakt websites. Wat zoekt u?") == ""
assert "branches" in fout(**r, tekst="Websites voor kapsalons. Wat zoekt u?"); assert "hoofdletter" in fout(**r, tekst="Riddersoft maakt websites. Wat zoekt u?")
print("PASS: controle vóór plaatsing")
