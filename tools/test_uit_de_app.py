"""Test voor uit_de_app.py: python3 tools/test_uit_de_app.py. Haalt niets van internet en plaatst niets."""
import base64, copy, datetime as dt, json, pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import uit_de_app as u

naam, kop, vandaag = "maker-test-5dab1630", "a" * 40, dt.date(2027, 1, 2)
plan, beeld, tekst = f"planning/2027-01-20-{naam}.json", f"output/{naam}.pdf", f"riddersoft/concepten/2027-01-20-{naam}.md"
post = dict(datum="2027-01-20", merk="RidderSoft", kanaal="linkedin_document", doel="urn:li:organization:147119137", sleutel="2027-01-20-maker-5dab1630", status="concept", titel="Test", alt="Beeld",
            media_url=f"https://raw.githubusercontent.com/{u.REPO}/main/{beeld}", tekst="RidderSoft maakt websites. Wat zoekt u?", eerste_reactie="Meer: https://riddersoft.nl/")
pr = dict(number=1, user=dict(login="smederijgroen"), head=dict(ref="maker/" + naam, sha=kop, repo=dict(full_name=u.REPO)))
def met(p=post, paden=(plan, beeld, tekst), status="added"):
    u.gh = lambda pad: [dict(filename=x, status=status) for x in paden] if "/files" in pad else dict(content=base64.b64encode(json.dumps([p]).encode()).decode())
def weigert(pr_=pr, **k):
    met(**k)
    try: u.lees_voorstel(pr_)
    except ValueError: return True
met(); goed = u.lees_voorstel(pr); assert goed["media_url"] == f"https://raw.githubusercontent.com/{u.REPO}/{kop}/{beeld}"
assert u.lees_voorstel({**pr, "head": {**pr["head"], "ref": "claude/iets"}}) is None
assert weigert({**pr, "user": dict(login="ander")}) and weigert({**pr, "head": {**pr["head"], "repo": dict(full_name="ander/social-media")}})
assert weigert(paden=(plan, beeld, tekst, "tools/controle.py")) and weigert(paden=(plan, beeld)) and weigert(status="modified")
for w in (dict(status="akkoord"), dict(datum="2027-01-21"), dict(media_url="https://voorbeeld.nl/a.pdf"), dict(extra="x"), dict(tekst=1)): assert weigert(p={**post, **w}), w
u.controle.haal = lambda url, *_: b"%PDF" + b"x" * 30_000
aan = {"aan": True, "merken": {"RidderSoft": True}}
def r(p=goed, s=aan, anderen=(), eerder=()): return u.ronde([p], s, list(anderen), list(eerder), vandaag)[0]
assert [x["status"] for x in r()] == ["akkoord"]
for s in ({}, {"aan": False, "merken": {"RidderSoft": True}}, {"aan": True}, {"aan": "true", "merken": {"RidderSoft": True}}, {"aan": True, "merken": {"RidderSoft": False}}): assert r(s=s) == [], s
assert r(eerder=r()) == [] and r(anderen=[{**goed, "sleutel": "b"}]) == [] and r({**goed, "datum": "2027-01-17"}) == [] and r({**goed, "tekst": "Riddersoft is mooi?"}) == []
assert len(u.ronde([goed, copy.deepcopy(goed)], aan, [], [], vandaag)[0]) == 1
assert json.loads((u.ROOT / "planning/uit-de-app.json").read_text())["aan"] is False, "de schakelaar hoort uit te staan"
print("PASS: voorstellen uit de app")
