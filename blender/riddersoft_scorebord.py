# RidderSoft-reel "Live scorebord": stalen bord met echte klapcijfers en staafjes aan een muur in raamlicht. Cycles.
# python riddersoft_scorebord.py --beelden 0-29 [--res 1080 1920] [--samples 40] [--out map]    of  --post  (stilstaand beeld)
import bpy, math, os, sys, json, random
from mathutils import Vector, Euler
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); TEX = HERE + "/tex"; SB = os.path.join(HERE, "..", "scorebord")
if not os.path.isdir(SB): SB = os.path.join(HERE, "..", "riddersoft", "scorebord")
av = sys.argv[1:]
def arg(n, d=None, k=1):
    if n in av: i = av.index(n); return av[i+1] if k == 1 else av[i+1:i+1+k]
    return d
POST = "--post" in av
C = json.load(open(SB + "/cijfers.json")); DVS, SMP, RS = C["Deuren van Staal"], C["Smederij Papendrecht"], C["Riddersoft"]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; D = bpy.data
TMP = os.path.abspath(arg("--out", "beelden")); os.makedirs(TMP, exist_ok=True); TT = "/tmp/sbtex"; os.makedirs(TT, exist_ok=True)
KOP = SB + "/BricolageGrotesque-600.ttf"; TXT = SB + "/SchibstedGrotesk-500.ttf"

def mat(n, c, r=.5, m=0, **kw):
    x = D.materials.new(n); x.use_nodes = True; b = x.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = m
    for k, v in kw.items(): b.inputs[k.replace("_", " ")].default_value = v
    return x
def geborsteld(n, c, r, m, schaal=(3, 1, 160), str_=.12):
    """Metaal met een fijne borstelrichting."""
    x = mat(n, c, r, m); t = x.node_tree; b = t.nodes["Principled BSDF"]; tc = t.nodes.new("ShaderNodeTexCoord"); mp = t.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = schaal
    no = t.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 4; no.inputs["Detail"].default_value = 6; bu = t.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = str_; bu.inputs["Distance"].default_value = .002
    mr = t.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = r-.12; mr.inputs["To Max"].default_value = r+.14
    t.links.new(tc.outputs["Object"], mp.inputs[0]); t.links.new(mp.outputs[0], no.inputs["Vector"]); t.links.new(no.outputs[0], bu.inputs["Height"]); t.links.new(bu.outputs[0], b.inputs["Normal"]); t.links.new(no.outputs[0], mr.inputs[0]); t.links.new(mr.outputs[0], b.inputs["Roughness"]); return x
def pbr(n, maat, tint):
    x = D.materials.new(n); x.use_nodes = True; t = x.node_tree; b = t.nodes["Principled BSDF"]; tc = t.nodes.new("ShaderNodeTexCoord"); mp = t.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1/maat,)*3
    t.links.new(tc.outputs["Object"], mp.inputs[0])
    def im(p, kleur):
        i = t.nodes.new("ShaderNodeTexImage"); i.image = D.images.load(f"{TEX}/painted_plaster_wall_{p}_2k.jpg"); i.projection = "BOX"
        if not kleur: i.image.colorspace_settings.name = "Non-Color"
        t.links.new(mp.outputs[0], i.inputs[0]); return i.outputs[0]
    hs = t.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = .35; t.links.new(im("diff", 1), hs.inputs["Color"])
    g = t.nodes.new("ShaderNodeMix"); g.data_type = "RGBA"; g.blend_type = "MULTIPLY"; g.inputs[0].default_value = 1; g.inputs[7].default_value = (*tint, 1); t.links.new(hs.outputs[0], g.inputs[6]); t.links.new(g.outputs[2], b.inputs["Base Color"])
    t.links.new(im("rough", 0), b.inputs["Roughness"]); nm = t.nodes.new("ShaderNodeNormalMap"); nm.inputs[0].default_value = .5; t.links.new(im("nor_gl", 0), nm.inputs[1]); t.links.new(nm.outputs[0], b.inputs["Normal"]); return x
def beeldmat(n, pad, ruw=.42):
    x = mat(n, (1, 1, 1), ruw); t = x.node_tree; i = t.nodes.new("ShaderNodeTexImage"); i.image = D.images.load(pad); t.links.new(i.outputs[0], t.nodes["Principled BSDF"].inputs["Base Color"]); return x
def obj(n, me, ouder=None, loc=(0, 0, 0)):
    o = D.objects.new(n, me); sc.collection.objects.link(o); o.parent = ouder; o.location = loc; return o
def leeg(n, loc, ouder=None): o = D.objects.new(n, None); sc.collection.objects.link(o); o.location = loc; o.parent = ouder; return o
def vorm(n, w, z0, z1, r, y0, y1, m, uvh=None, hoeken=(1, 1, 1, 1), zij=None):
    """Plaatje in het xz-vlak, voorkant op y0, achterkant op y1; hoeken: rb, lb, lo, ro afgerond. uvh: hele hoogte voor de textuur."""
    P = []
    for (cx, cz, a0), h in zip(((w/2-r, z1-r, 0), (-w/2+r, z1-r, 90), (-w/2+r, z0+r, 180), (w/2-r, z0+r, 270)), hoeken):
        if h: P += [(cx+r*math.cos(math.radians(a0+i*11.25)), cz+r*math.sin(math.radians(a0+i*11.25))) for i in range(9)]
        else: s = {0: (1, 1), 90: (-1, 1), 180: (-1, -1), 270: (1, -1)}[a0]; P.append((cx+s[0]*r, cz+s[1]*r))
    k = len(P); v = [(x, y0, z) for x, z in P] + [(x, y1, z) for x, z in P]
    f = [tuple(range(k-1, -1, -1)) if y0 > y1 else tuple(range(k)), tuple(range(k, 2*k)) if y0 > y1 else tuple(range(2*k-1, k-1, -1))] + [(i, k+i, k+(i+1) % k, (i+1) % k) for i in range(k)]
    me = D.meshes.new(n); me.from_pydata(v, [], f); me.materials.append(m); me.materials.append(zij or m); me.materials.append(zij or m)
    for i, p in enumerate(me.polygons): p.material_index = 0 if i == 0 else 1
    if uvh:
        uv = me.uv_layers.new()
        for l in me.loops: c = v[l.vertex_index]; uv.data[l.index].uv = (c[0]/w+.5, c[2]/uvh+.5)
    me.update(); bpy_norm(me); return me
def bpy_norm(me):
    import bmesh
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
def bol(n, r, m, loc, plat=.5):
    import bmesh
    me = D.meshes.new(n); b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=40, v_segments=24, radius=r); b.to_mesh(me); b.free(); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    o = obj(n, me, None, loc); o.scale.y = plat; return o
def bev(o, b, s=4):
    m = o.modifiers.new("b", "BEVEL"); m.width = b; m.segments = s; m.limit_method = "ANGLE"; m.angle_limit = math.radians(40); return o

staal = geborsteld("Bord", (.030, .031, .035), .46, .75); diep = mat("Uitsparing", (.006, .006, .007), .6); messing = geborsteld("Messing", (.62, .40, .15), .28, 1, (40, 40, 40), .05)
kaartzij = mat("Kaartrand", (.55, .52, .46), .5); donkerzij = mat("Kaartrand donker", (.04, .04, .045), .5); as_ = mat("As", (.35, .35, .36), .3, 1)
staaf = geborsteld("Staafje", (.62, .63, .65), .34, .9, (160, 160, 3), .08); oranje = mat("Oranje lak", (.80, .20, .035), .28, 0, Coat_Weight=.6); muur = pbr("Muur", 1.6, (.98, .93, .86))

# ---------- tekst op kaarten ----------
def kleurtje(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def kaart_cijfer(t, W=448):
    H = 760; p = f"{TT}/c{ord(t)}_{W}.png"; im = Image.new("RGB", (W, H), kleurtje("#F4EFE4")); d = ImageDraw.Draw(im)
    if t == "%": f = ImageFont.truetype(KOP, 420)
    else: f = ImageFont.truetype(KOP, 620)
    if t in ".": d.text((W/2, 585), t, font=f, fill=kleurtje("#16181C"), anchor="ms")
    elif t != " ":
        b = d.textbbox((0, 0), t, font=f); d.text((W/2-(b[0]+b[2])/2, H/2-(b[1]+b[3])/2), t, font=f, fill=kleurtje("#16181C"))
    im.save(p); return p
def kaart_regel(n, w, h, regels):
    p = f"{TT}/{n}.png"; S = 2400; im = Image.new("RGB", (int(w*S), int(h*S)), kleurtje("#2A2C31")); d = ImageDraw.Draw(im)
    for tekst, letter, maat, z, kl in regels: d.text((.03*S, z*S), tekst, font=ImageFont.truetype(letter, int(maat*S)), fill=kleurtje(kl), anchor="lm")
    im.save(p); return p

class Klap:
    """Een klapkaart: vaste boven- en onderhelft plus een blad dat omvalt. toon(i, f): van teken i naar i+1, f van 0 tot 1."""
    def __init__(s, n, w, h, loc, zij, ouder=None):
        s.w, s.h, s.n, s.zij, s.m = w, h, n, zij, {}; s.e = leeg(n, loc, ouder); r = min(.012, h*.08); s.r = r; g = .0011; s.g = g
        obj(n+"bak", vorm(n+"bak", w+.012, -h/2-.006, h/2+.006, r+.004, -.0008, .006, diep), s.e)
        s.b = obj(n+"b", D.meshes.new("x"), s.e); s.o = obj(n+"o", D.meshes.new("x"), s.e); s.as_ = leeg(n+"as", (0, -.006, 0), s.e); s.v = obj(n+"v", D.meshes.new("x"), s.as_); s.a = obj(n+"a", D.meshes.new("x"), s.as_)
        for k in (-1, 1): obj(n+"pen", vorm(n+"pen", .006, -.010, .010, .0015, -.013, -.001, as_), s.e, (k*(w/2-.001), 0, 0))
    def kaart(s, sleutel, pad):
        if sleutel in s.m: return
        m = beeldmat(f"{s.n}{sleutel}", pad); w, h, r, g = s.w, s.h, s.r, s.g
        s.m[sleutel] = dict(
            b=vorm("b", w, g, h/2, r, -.004, -.002, m, h, (1, 1, 0, 0), s.zij), o=vorm("o", w, -h/2, -g, r, -.004, -.002, m, h, (0, 0, 1, 1), s.zij),
            v=vorm("v", w, g, h/2, r, -.0012, -.0001, m, h, (1, 1, 0, 0), s.zij), a=s.achter(m))
    def achter(s, m):
        # onderhelft van de nieuwe kaart, op de achterkant van het blad (staat gespiegeld zolang het blad omhoog wijst)
        me = vorm("a", s.w, -s.h/2, -s.g, s.r, -.0012, -.0001, m, s.h, (0, 0, 1, 1), s.zij)
        for v in me.vertices: v.co.y, v.co.z = -v.co.y, -v.co.z
        me.update(); return me
    def toon(s, oud, nieuw, f):
        bezig = 0 < f < 1; s.b.data = s.m[nieuw if f > 0 else oud]["b"]; s.o.data = s.m[nieuw if f >= 1 else oud]["o"]
        for o in (s.v, s.a): o.hide_render = not bezig
        if bezig: s.v.data = s.m[oud]["v"]; s.a.data = s.m[nieuw]["a"]; s.as_.rotation_euler.x = math.pi*f**1.7

# ---------- bord ----------
BB, BH = 1.0, 1.46
bev(obj("Bord", vorm("Bord", BB, -BH/2, BH/2, .05, -.045, -.012, staal), None), .004, 4)
obj("Achterplaat", vorm("ap", BB-.1, -BH/2+.05, BH/2-.05, .03, -.012, 0, diep))
YB = -.045
for x in (-.455, .455):
    for z in (-.685, .685): bol("Bout", .015, messing, (x, YB, z), .55)
CW, CH, CG = .112, .20, .0093
def rij(z, n="k", h=CH): return [Klap(f"{n}{i}_", CW, h, ((i-3)*(CW+CG), YB, z), kaartzij) for i in range(7)]
TEKENS = " 0123456789.+%?"
PAD = {t: kaart_cijfer(t) for t in TEKENS}
staven = []
if not POST:
    cijfers = rij(.345)
    for k in cijfers: [k.kaart(t, PAD[t]) for t in TEKENS]
    titel = Klap("titel", .84, .105, (0, YB, .555), donkerzij); naam = Klap("naam", .84, .19, (0, YB, .115), donkerzij)
    TITELS = {"leeg": "", "getoond": "Meest getoond in Google", "groei": "Vaker getoond in Google", "dag": "Drukste dag", "u": "En uw bedrijf?"}
    NAMEN = {"leeg": ("", ""), "getoond": ("Deuren van Staal", "keer getoond in 28 dagen"), "groei": ("Smederij Papendrecht", "van 51.108 naar 76.696 in 28 dagen"), "dag": ("Deuren van Staal", "keer getoond op zaterdag 19 december"), "u": ("Welk getal staat hier?", "Wij zoeken het graag voor u uit")}
    for k, t in TITELS.items(): titel.kaart(k, kaart_regel("t_"+k, .84, .105, [(t, KOP, .056, .0525, "#FFFFFF")]))
    for k, (a, b) in NAMEN.items(): naam.kaart(k, kaart_regel("n_"+k, .84, .19, [(a, KOP, .068, .050, "#FFFFFF"), (b, TXT, .040, .142, "#D5D8DC")]))
    # staafjes in een verzonken bak
    ZB, SH = -.565, .46
    obj("Bak", vorm("Bak", .87, ZB-.018, ZB+SH+.045, .014, YB-.0006, YB+.01, diep))
    for i in range(28):
        o = obj(f"Staaf{i}", vorm("s", .0215, 0, 1, .004, -.020, -.001, staaf, None, (0, 0, 0, 0)), None, ((i-13.5)*.0302, YB, ZB)); staven.append(o)
    top = obj("StaafTop", vorm("st", .0215, 0, 1, .004, -.0215, -.001, oranje, None, (0, 0, 0, 0)), None, (0, YB, ZB))
    lab = obj("Label", vorm("lab", .84, -.021, .021, .006, YB-.0008, YB+.001, beeldmat("lab", kaart_regel("lab", .84, .042, [("Per dag getoond in Google, 28 nov. t/m 25 dec.", TXT, .0265, .021, "#E6E7E9")])), .042), None, (0, 0, -.628))

# ---------- tijdlijn (30 b/s) ----------
FPS = 30; EIND = 600
def tekst7(s): return s.rjust(7)
STANDEN = [("leeg", "       "), ("getoond", "108.486"), ("groei", "+50%"), ("dag", "5.986"), ("u", "?.???")]
random.seed(4)
def reeks_kleppen():
    """Per cijfer een lijst (beeld, duur, oud, nieuw). Ook gebruikt voor het geluid."""
    R = []
    for i in range(7):
        L = []; nu = random.choice("0123456789") if i else "2"
        def draai(t0, t1, doel, stap=4.0):
            nonlocal nu
            t = t0
            while t + stap*2 < t1:
                n = random.choice([c for c in "0123456789" if c != nu]); L.append((t, stap, nu, n)); nu = n; t += stap
            if doel != nu: L.append((t, 7.0, nu, doel)); nu = doel
        draai(0, 100+i*7, tekst7("108.486")[i])
        for b, doel in ((212, "+50%"), (326, "5.986"), (462, "?.???")): draai(b+i*2, b+24+i*4, tekst7(doel)[i], 4.0)
        R.append(L)
    return R
KL = reeks_kleppen()
REGEL = [(66, 11, "leeg", "getoond"), (214, 11, "getoond", "groei"), (330, 11, "groei", "dag"), (464, 11, "dag", "u")]
def zet(k, L, f, begin):
    st = (begin, begin, 0)
    for t, d, a, b in L:
        if f >= t: st = (a, b, min(1, (f-t)/d))
    k.toon(*st)
def zacht(x): x = max(0, min(1, x)); return x*x*(3-2*x)
def veer(x):
    x = max(0, x); return 1 - math.exp(-6*x)*math.cos(9*x) if x < 2 else 1
N_ = lambda r: [v/max(r) for v in r]
REEKSEN = [(78, N_(DVS)), (222, N_(SMP)), (340, N_(DVS)), (470, [.02]*28)]
def hoogtes(f):
    h = [.02]*28; i_top = None
    for t, r in REEKSEN:
        for i in range(28):
            q = (f-t-i*1.6)/30; h[i] += (r[i]-h[i])*veer(q) if q > 0 else 0
        if f >= t+28*1.6: i_top = r.index(max(r)) if max(r) > .5 else None
    # oranje pas als de reeks staat
    huidig = [k for k, (t, r) in enumerate(REEKSEN) if f >= t]
    if huidig:
        t, r = REEKSEN[huidig[-1]]; j = r.index(max(r)); i_top = j if max(r) > .5 and f >= t+j*1.6+6 else None
    return h, i_top
def stel(f):
    for i, k in enumerate(cijfers): zet(k, KL[i], f, KL[i][0][2])
    L = [(t, d, a, b) for t, d, a, b in REGEL]; zet(titel, L, f, "leeg"); zet(naam, [(t+5, d, a, b) for t, d, a, b in L], f, "leeg")
    h, j = hoogtes(f)
    for i, o in enumerate(staven): o.scale.z = max(.004, h[i]*SH); o.hide_render = i == j
    top.hide_render = j is None
    if j is not None: top.location.x = staven[j].location.x; top.scale.z = max(.004, h[j]*SH)

# ---------- licht ----------
obj("Muur", vorm("Muur", 8, -4, 4, .01, 0, .1, muur))
w = D.worlds.new("w"); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (.80, .87, 1, 1); b.inputs[1].default_value = .42
l = D.lights.new("Zon", "SUN"); l.energy = 4.6; l.angle = math.radians(1.1); l.color = (1, .83, .64); zon = D.objects.new("Zon", l); sc.collection.objects.link(zon)
ZR = Vector((-.62, -.95, .62)).normalized(); zon.rotation_euler = ZR.to_track_quat("Z", "Y").to_euler()
raam = leeg("Raam", ZR*2.2); raam.rotation_euler = zon.rotation_euler
for i, (x, y, bw, bh) in enumerate([(-.62, 0, .07, 6), (.30, 0, .07, 6), (1.22, 0, .07, 6), (0, .74, 6, .07), (0, -.52, 6, .07)]):
    me = D.meshes.new("r"); me.from_pydata([(-bw/2, -bh/2, 0), (bw/2, -bh/2, 0), (bw/2, bh/2, 0), (-bw/2, bh/2, 0)], [], [(0, 1, 2, 3)]); o = obj(f"Roede{i}", me, raam, (x, y, 0)); o.visible_camera = o.visible_diffuse = o.visible_glossy = False
def vlak(loc, naar, a, bb, watt, kl):
    l = D.lights.new("v", "AREA"); l.shape = "RECTANGLE"; l.size = a; l.size_y = bb; l.energy = watt; l.color = kl; o = D.objects.new("v", l); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(naar)-Vector(loc)).to_track_quat("-Z", "Y").to_euler(); o.visible_camera = False
vlak((2.2, -2.2, .8), (0, 0, 0), 1.6, 2.4, 26, (.86, .92, 1)); vlak((-1.4, -2.6, 2.2), (0, 0, 0), 2, 1, 22, (1, .93, .85))

# ---------- camera ----------
cam = D.objects.new("Camera", D.cameras.new("Camera")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_fit = "HORIZONTAL"; cam.data.sensor_width = 24; cam.data.clip_start = .01
def kijk(p, naar, mm, f=0):
    cam.location = p; cam.rotation_euler = (Vector(naar)-Vector(p)).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = mm; cam.data.dof.use_dof = f > 0
    if f: cam.data.dof.aperture_fstop = f; cam.data.dof.focus_distance = (Vector(naar)-Vector(p)).length
mix = lambda a, b, q: tuple(x+(y-x)*q for x, y in zip(a, b))
SHOTS = [  # begin, eind, camera van, naar, kijkpunt van, naar, lens, diafragma
    (0, 74, (-.42, -1.02, .20), (-.30, -.92, .24), (-.03, YB, .40), (.02, YB, .37), 34, 2.8),
    (74, 208, (.12, -2.72, .16), (0, -2.42, .14), (0, YB, .15), (0, YB, .15), 50, 0),
    (208, 322, (.70, -1.42, .06), (.42, -1.62, .10), (.03, YB, .33), (0, YB, .27), 37, 4),
    (322, 392, (-.50, -.92, -.50), (.02, -1.02, -.42), (-.16, YB, -.30), (.16, YB, -.28), 34, 2.8),
    (392, 456, (.16, -2.0, .10), (0, -2.42, .10), (.0, YB, .06), (0, YB, .13), 50, 0),
    (456, 601, (0, -2.42, .10), (0, -2.72, .16), (0, YB, .13), (0, YB, .20), 50, 0)]
def camera(f):
    for a, e, p0, p1, n0, n1, mm, d in SHOTS:
        if a <= f < e: q = (f-a)/(e-a); q = q if a in (0,) else 1-(1-q)**1.8; kijk(mix(p0, p1, q), mix(n0, n1, q), mm, d); return
def raamloop(f): raam.location = ZR*2.2 + zon.rotation_euler.to_matrix() @ Vector((-.10+.20*f/EIND, .04*f/EIND, 0))

r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(arg("--samples", 40)); sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03; sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPENIMAGEDENOISE"
sc.cycles.max_bounces = 5; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 3; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.sample_clamp_indirect = 4
r.use_persistent_data = True; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 95; sc.view_settings.view_transform = "Khronos PBR Neutral"; sc.view_settings.exposure = .3
r.resolution_x, r.resolution_y = (int(v) for v in arg("--res", ("1080", "1920"), 2))
if __name__ == "__main__" and not POST:
    if "--geluid" in av:
        json.dump({"klein": [[t+d, i] for i, L in enumerate(KL) for t, d, a, b in L], "groot": [t+d+x for t, d, a, b in REGEL for x in (0, 5)]}, open(TMP + "/kleppen.json", "w")); sys.exit()
    B = arg("--beelden", "0"); 
    F = range(int(B.split("-")[0]), int(B.split("-")[1])+1) if "-" in B else [int(x) for x in B.split(",")]
    for f in F: stel(f); camera(f); raamloop(f); r.filepath = f"{TMP}/{f:04d}.jpg"; bpy.ops.render.render(write_still=True)

if __name__ == "__main__" and POST:
    PAD2 = {t: kaart_cijfer(t, 520) for t in TEKENS}
    k = Klap("titel", .84, .125, (0, YB, .565), donkerzij); k.kaart("t", kaart_regel("p_t", .84, .125, [("Wie staat er bovenaan?", KOP, .062, .0625, "#FFFFFF")])); k.toon("t", "t", 0)
    for j, (nm, r_) in enumerate((("Deuren van Staal", DVS), ("Smederij Papendrecht", SMP), ("RidderSoft", RS))):
        z = .425 - j*.335; k = Klap(f"n{j}", .84, .085, (0, YB, z), donkerzij); k.kaart("t", kaart_regel(f"p_n{j}", .84, .085, [(f"{j+1}", TXT, .046, .0425, "#EE8A3C"), (f"     {nm}", KOP, .046, .0425, "#FFFFFF")])); k.toon("t", "t", 0)
        for q, c in zip(rij(z-.145, f"p{j}", .168), tekst7(f"{sum(r_):,}".replace(",", "."))): q.kaart(c, PAD2[c]); q.toon(c, c, 0)
    obj("Label", vorm("lab", .84, -.023, .023, .006, YB-.0008, YB+.001, beeldmat("lab", kaart_regel("p_lab", .84, .046, [("Keer getoond in Google, 28 nov. t/m 25 dec.", TXT, .030, .023, "#E6E7E9")])), .046), None, (0, 0, -.628))
    raamloop(300)
    for naam_, X, Y, z in (("post", 1080, 1350, 2.66), ("google", 1200, 900, 4.55)):
        r.resolution_x, r.resolution_y = X, Y; r.resolution_percentage = int(arg("--pct", 100)); kijk((.10, -z, .02), (0, YB, 0), 50); r.filepath = f"{TMP}/{naam_}.jpg"; bpy.ops.render.render(write_still=True)
if __name__ == "__main__" and "--googlebeeld" in av:   # stilstaand beeld uit de reel voor het Google-bericht
    stel(200); raamloop(200); r.resolution_x, r.resolution_y = 1200, 900; kijk((.10, -4.55, .02), (0, YB, 0), 50); r.filepath = f"{TMP}/reel-google.jpg"; bpy.ops.render.render(write_still=True)
