# Vistamont: frameloze glasbalustrade op een dakterras, avondversie: schemerlucht, warm licht binnen en lantaarns op het terras.
# Fotorealistisch met Cycles, CC0-modellen, -texturen en -HDRI van Poly Haven (map assets/ en tex/).
# Gebruik: python3.11 vistamont_dakterras_avond.py --shot N1 --frames 1-1 --res 1080 1090 --samples 40 --out map
#          opties: --glas helder|grijs|brons|mat  --profiel zwart|wit
import bpy, math, os, sys, logging, random
from mathutils import Vector
logging.disable(logging.CRITICAL)

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "assets")
TEX = os.path.join(HERE, "tex")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
def arg(name, n=1, default=None):
    if name in argv:
        i = argv.index(name); v = argv[i + 1:i + 1 + n]
        return v if n > 1 else v[0]
    return default

SHOT = arg("--shot", default="A")
GLAS = arg("--glas", default="helder")
PROFIEL_KLEUR = arg("--profiel", default="zwart")
RES = [int(x) for x in arg("--res", 2, ["1080", "1090"])]
SAMPLES = int(arg("--samples", default="40"))
OUT = arg("--out", default=os.path.join(HERE, "render"))
FR = arg("--frames", default=None)
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------- materialen ----------
def principled(name, color=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    for k, v in kw.items(): b.inputs[k].default_value = v
    return m

def pbr(name, folder, size, rot=0.0, tint=None, rough_mul=1.0, sat=1.0, nstr=0.6):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1 / size, 1 / size, 1 / size)
    mp.inputs["Rotation"].default_value = (0, 0, rot)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    d = os.path.join(A, folder, "textures")
    def img(kind, colour=False):
        f = [x for x in os.listdir(d) if f"_{kind}_" in x]
        if not f: return None
        n = nt.nodes.new("ShaderNodeTexImage"); n.projection = "BOX"; n.projection_blend = 0.2
        n.image = bpy.data.images.load(os.path.join(d, f[0]))
        if not colour: n.image.colorspace_settings.name = "Non-Color"
        nt.links.new(mp.outputs[0], n.inputs["Vector"]); return n
    dif = img("diff", True); out = dif.outputs["Color"]
    if sat != 1.0:
        hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = sat
        nt.links.new(out, hs.inputs["Color"]); out = hs.outputs["Color"]
    if tint:
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
        mix.inputs[0].default_value = 1; mix.inputs[7].default_value = (*tint, 1)
        nt.links.new(out, mix.inputs[6]); out = mix.outputs[2]
    nt.links.new(out, b.inputs["Base Color"])
    r = img("rough"); rout = r.outputs["Color"] if r else None
    if r is None:
        arm = img("arm")
        if arm:
            sep = nt.nodes.new("ShaderNodeSeparateColor"); nt.links.new(arm.outputs["Color"], sep.inputs[0]); rout = sep.outputs[1]
    if rout is not None:
        mt = nt.nodes.new("ShaderNodeMath"); mt.operation = "MULTIPLY"; mt.inputs[1].default_value = rough_mul
        nt.links.new(rout, mt.inputs[0]); nt.links.new(mt.outputs[0], b.inputs["Roughness"])
    n = img("nor_gl")
    if n:
        nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nstr
        nt.links.new(n.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    return m

M_BAKSTEEN = pbr("Baksteen", "brick_wall_10", 2.0, sat=0.75, tint=(1.25, 1.12, 1.0))
def tegels(name, size=0.6):
    """Keramische terrastegels 60x60 in licht betongrijs, met smalle voeg en kleine kleurverschillen."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    bt = nt.nodes.new("ShaderNodeTexBrick")
    bt.offset = 0.0; bt.squash = 1.0
    bt.inputs["Scale"].default_value = 1.0
    bt.inputs["Mortar Size"].default_value = 0.004
    bt.inputs["Mortar Smooth"].default_value = 0.3
    bt.inputs["Bias"].default_value = 0.0
    bt.inputs["Brick Width"].default_value = size
    bt.inputs["Row Height"].default_value = size
    bt.inputs["Color1"].default_value = (0.6, 0.57, 0.53, 1)
    bt.inputs["Color2"].default_value = (0.55, 0.52, 0.48, 1)
    bt.inputs["Mortar"].default_value = (0.22, 0.22, 0.21, 1)
    nt.links.new(tc.outputs["Object"], bt.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 18; nz.inputs["Detail"].default_value = 8
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "OVERLAY"
    mix.inputs[0].default_value = 0.25
    nt.links.new(bt.outputs["Color"], mix.inputs[6]); nt.links.new(nz.outputs["Fac"], mix.inputs[7])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    rr = nt.nodes.new("ShaderNodeMapRange"); rr.inputs[3].default_value = 0.55; rr.inputs[4].default_value = 0.8
    nt.links.new(nz.outputs["Fac"], rr.inputs[0]); nt.links.new(rr.outputs[0], b.inputs["Roughness"])
    bm = nt.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = 0.4
    nt.links.new(bt.outputs["Fac"], bm.inputs["Height"]); nt.links.new(bm.outputs[0], b.inputs["Normal"])
    return m
M_TEGEL = tegels("Terrastegels")
M_PATIO = pbr("Patio", "concrete_pavers", 1.8, tint=(0.95, 0.94, 0.92))
M_GRAS = pbr("Gazon", "aerial_grass_rock", 4.0, tint=(0.75, 0.95, 0.6), sat=1.1)
M_HOUT = pbr("Schutting", "wood_planks_grey", 1.6, rot=math.pi / 2, tint=(0.42, 0.4, 0.38))
M_TRIM = principled("Daktrim", (0.03, 0.03, 0.032), 0.4, 0.8)
M_KOZIJN = principled("Kozijn", (0.025, 0.025, 0.027), 0.4, 0.6)
M_PROF = principled("Profiel", (0.02, 0.02, 0.022) if PROFIEL_KLEUR == "zwart" else (0.88, 0.88, 0.87), 0.35, 0.6)
M_STUC = principled("Stuc dagkant", (0.86, 0.85, 0.82), 0.8)
M_BINNEN = principled("Binnen", (0.8, 0.77, 0.72), 0.8)
M_EIKVLOER = pbr("Eiken binnen", "wood_planks_grey", 1.4, tint=(1.3, 1.05, 0.8))
M_KUSSEN = principled("Kussen", (0.78, 0.74, 0.66), 0.95, **{"Sheen Weight": 0.5})
M_PLAID = principled("Plaid", (0.42, 0.36, 0.28), 1.0, **{"Sheen Weight": 0.8})

glas = {"helder": ((0.97, 0.99, 0.98), 0.0), "grijs": ((0.32, 0.33, 0.34), 0.0),
        "brons": ((0.64, 0.5, 0.37), 0.0), "mat": ((0.96, 0.98, 0.97), 0.3)}[GLAS]
M_GLAS = principled("Glas", glas[0], glas[1], **{"Transmission Weight": 1.0, "IOR": 1.52})
M_RAND = principled("Glasrand", (0.36, 0.58, 0.5), 0.05, **{"Transmission Weight": 0.85, "IOR": 1.52})
M_RUIT = principled("Ruit", (0.95, 0.97, 0.97), 0.0, **{"Transmission Weight": 1.0, "IOR": 1.52})

def box(name, c, s, m, bevel=0.003):
    bpy.ops.mesh.primitive_cube_add(location=c)
    o = bpy.context.object; o.name = name
    o.scale = (s[0] / 2, s[1] / 2, s[2] / 2)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = 2; bv.limit_method = "ANGLE"
    o.data.materials.append(m); return o

def cut(target, c, s):
    h = box("gat", c, s, M_KOZIJN, bevel=0); h.hide_render = True; h.hide_viewport = True
    md = target.modifiers.new("gat", "BOOLEAN"); md.object = h; md.operation = "DIFFERENCE"; md.solver = "EXACT"

_cache = {}
def imp(slug, loc, rot=0.0, scale=1.0, keep=None):
    if slug in _cache:
        # zelfde model nog een keer: nieuwe objecten die de geometrie delen (instanties)
        root = bpy.data.objects.new(slug + " root", None); sc.collection.objects.link(root)
        src = _cache[slug]
        for o in src.children:
            n = o.copy(); sc.collection.objects.link(n); n.parent = root
        root.location = loc; root.rotation_euler.z = rot; root.scale = (scale,) * 3
        return root
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(A, slug, slug + ".gltf"))
    new = [o for o in bpy.data.objects if o not in before]
    if keep:
        for o in list(new):
            if o.type == "MESH" and not any(k in o.name for k in keep):
                bpy.data.objects.remove(o); new.remove(o)
    root = bpy.data.objects.new(slug + " root", None); sc.collection.objects.link(root)
    for o in new:
        if o.parent is None: o.parent = root
    root.location = loc; root.rotation_euler.z = rot; root.scale = (scale,) * 3
    if not keep: _cache[slug] = root
    return root

# ---------- woning ----------
# achtergevel hoofdhuis op y=0 (tuin aan de -y kant), aanbouw y -4.2..0
HX0, HX1, HD, HH = -4.6, 4.6, 8.0, 6.3
AX0, AX1, AY0 = -3.6, 3.0, -4.2          # aanbouw
AH = 3.0                                  # bovenkant dakconstructie aanbouw
TV = AH + 0.12                            # bovenkant terrastegels (op tegeldragers)

huis = box("Hoofdhuis", (0, HD / 2, HH / 2), (HX1 - HX0, HD, HH), M_BAKSTEEN, 0)
aanbouw = box("Aanbouw", ((AX0 + AX1) / 2, AY0 / 2, AH / 2), (AX1 - AX0, -AY0, AH), M_BAKSTEEN, 0)
# daktrim hoofdhuis en aanbouw
box("Daktrim huis", (0, HD / 2, HH + 0.06), (HX1 - HX0 + 0.06, HD + 0.06, 0.18), M_TRIM, 0.004)
for nm_, c, s in [("Trim achter", ((AX0 + AX1) / 2, AY0 - 0.02, AH + 0.06), (AX1 - AX0 + 0.08, 0.05, 0.26)),
                  ("Trim links", (AX0 - 0.02, AY0 / 2, AH + 0.06), (0.05, -AY0, 0.26)),
                  ("Trim rechts", (AX1 + 0.02, AY0 / 2, AH + 0.06), (0.05, -AY0, 0.26))]:
    box(nm_, c, s, M_TRIM, 0.004)
# terrasvloer
box("Terras", ((AX0 + AX1) / 2, AY0 / 2, AH + 0.06), (AX1 - AX0 - 0.02, -AY0 - 0.02, 0.12), M_TEGEL, 0.002)

def pui(name, wall, x0, x1, z0, z1, y, delen, diep=True, raam=False, marge=0.8):
    """Aluminium schuifpui of raam in de gevel op vlak y (gevel kijkt naar -y).
    Opening alleen door de buitenmuur (dagkanten in baksteen), kozijn 10 cm terug in het gat,
    daarachter een echte kamer met stucwerk, houten vloer en wat meubels."""
    W = 0.3                                   # dikte buitenmuur
    cut(wall, ((x0 + x1) / 2, y + W / 2 - 0.05, (z0 + z1) / 2), (x1 - x0, W + 0.1, z1 - z0))
    D = 3.6 if diep else 1.2
    rx0, rx1 = x0 - (marge if diep else 0.2), x1 + (marge if diep else 0.2)
    rz0 = z0 if not raam else z0 - 0.9
    rz1 = z1 + 0.3
    cut(wall, ((rx0 + rx1) / 2, y + W + D / 2, (rz0 + rz1) / 2), (rx1 - rx0, D, rz1 - rz0))
    cx, ry = (rx0 + rx1) / 2, y + W + D / 2
    e = 0.004
    box(name + " vloer", (cx, ry, rz0 + 0.01), (rx1 - rx0 - e, D - e, 0.02), M_EIKVLOER, 0)
    box(name + " plafond", (cx, ry, rz1 - 0.01), (rx1 - rx0 - e, D - e, 0.02), M_STUC, 0)
    box(name + " achterwand", (cx, y + W + D - 0.01 - e, (rz0 + rz1) / 2), (rx1 - rx0 - e, 0.02, rz1 - rz0 - e), M_BINNEN, 0)
    for sx in (-1, 1):
        box(name + " zijwand", ((rx1 if sx > 0 else rx0) - sx * (0.01 + e), ry, (rz0 + rz1) / 2), (0.02, D - e, rz1 - rz0 - e), M_STUC, 0)
    box(name + " binnenkant gevel", (cx, y + W + 0.01 + e, (rz0 + rz1) / 2), (rx1 - rx0 - e, 0.02, rz1 - rz0 - e), M_STUC, 0)
    cut(bpy.data.objects[name + " binnenkant gevel"], ((x0 + x1) / 2, y + W, (z0 + z1) / 2), (x1 - x0, 0.2, z1 - z0))
    if diep:
        box(name + " dressoir", (cx + 0.9, y + W + D - 0.3, rz0 + 0.33), (2.0, 0.42, 0.62), M_EIKVLOER, 0.004)
        box(name + " tafelblad", (cx - 0.6, y + W + 1.7, rz0 + 0.74), (1.8, 0.9, 0.04), M_EIKVLOER, 0.003)
        for tx in (-1, 1):
            box(name + " tafelpoot", (cx - 0.6 + tx * 0.8, y + W + 1.7, rz0 + 0.36), (0.06, 0.8, 0.72), M_KOZIJN, 0.003)
    # kozijn: 10 cm terug in de opening
    ky = y + 0.10; F = 0.06; KD = 0.07
    box(name + " kozijn boven", ((x0 + x1) / 2, ky + KD / 2, z1 - F / 2), (x1 - x0, KD, F), M_KOZIJN, 0.002)
    box(name + " kozijn onder", ((x0 + x1) / 2, ky + KD / 2, z0 + F / 2 * (1 if raam else 0.5)), (x1 - x0, KD, F if raam else F / 2), M_KOZIJN, 0.002)
    for sx in (x0 + F / 2, x1 - F / 2):
        box(name + " kozijn stijl", (sx, ky + KD / 2, (z0 + z1) / 2), (F, KD, z1 - z0), M_KOZIJN, 0.002)
    # schuifdelen in twee sporen, met overlap bij de stijlen
    ix0, ix1, iz0, iz1 = x0 + F, x1 - F, z0 + (F if raam else F / 2), z1 - F
    pw = (ix1 - ix0) / delen; ov = 0.025; S = 0.045
    for i in range(delen):
        a = ix0 + i * pw - (ov if i > 0 else 0); b = ix0 + (i + 1) * pw + (ov if i < delen - 1 else 0)
        yy = ky + (0.018 if i % 2 == 0 else 0.048)
        for xx in (a + S / 2, b - S / 2):
            box(f"{name} deel {i} stijl", (xx, yy, (iz0 + iz1) / 2), (S, 0.026, iz1 - iz0), M_KOZIJN, 0.002)
        for zz in (iz0 + S / 2, iz1 - S / 2):
            box(f"{name} deel {i} regel", ((a + b) / 2, yy, zz), (b - a, 0.026, S), M_KOZIJN, 0.002)
        box(f"{name} deel {i} glas", ((a + b) / 2, yy, (iz0 + iz1) / 2), (b - a - 2 * S + 0.01, 0.008, iz1 - iz0 - 2 * S + 0.01), M_RUIT, 0)
    if raam:
        # aluminium waterslag onder het raam
        box(name + " waterslag", ((x0 + x1) / 2, y + 0.04, z0 - 0.01), (x1 - x0 + 0.06, 0.13, 0.03), M_TRIM, 0.003)
    else:
        box(name + " dorpel", ((x0 + x1) / 2, y + 0.06, z0 - 0.005), (x1 - x0, 0.16, 0.03), M_TRIM, 0.003)

pui("Pui aanbouw", aanbouw, -2.8, 2.2, 0.02, 2.5, AY0, 4, marge=0.45)
pui("Pui terras", huis, -2.5, 1.3, TV, TV + 2.35, 0.0, 3)
pui("Raam rechts boven", huis, 2.3, 3.7, TV + 0.75, TV + 2.35, 0.0, 2, diep=False, raam=True)
pui("Raam beneden rechts", huis, 3.4, 4.2, 0.6, 2.4, 0.0, 1, diep=False, raam=True)
# binnenlicht
bpy.ops.object.light_add(type="AREA", location=(-0.6, 1.4, TV + 2.2), rotation=(0, 0, 0))
l = bpy.context.object.data; l.energy = 30; l.size = 2.5; l.color = (1.0, 0.82, 0.6); bpy.context.object.visible_camera = False; bpy.context.object.visible_glossy = False
bpy.ops.object.light_add(type="AREA", location=(-0.3, AY0 + 1.6, 2.5), rotation=(0, 0, 0))
l = bpy.context.object.data; l.energy = 40; l.size = 3; l.color = (1.0, 0.82, 0.6); bpy.context.object.visible_camera = False; bpy.context.object.visible_glossy = False

# ---------- tuin ----------
box("Gazon", (0, -6, -0.03), (40, 40, 0.06), M_GRAS, 0)
box("Verte", (0, -60, -0.05), (300, 70, 0.06), principled("Verte gras", (0.16, 0.24, 0.09), 0.9), 0)
box("Patio", ((AX0 + AX1) / 2, AY0 - 1.6, 0.0), (AX1 - AX0 + 1.6, 3.2, 0.04), M_PATIO, 0)
for sx in (-1, 1):
    box(f"Schutting {sx}", (sx * 6.2, -9, 0.9), (0.05, 18, 1.8), M_HOUT, 0)
box("Schutting achter", (0, -18, 0.9), (12.4, 0.05, 1.8), M_HOUT, 0)
# buurhuizen
for sx in (-1, 1):
    box(f"Buurhuis {sx}", (sx * 11.0, 4, 3.4), (9, 8, 6.8), M_BAKSTEEN, 0)
    box(f"Buurtrim {sx}", (sx * 11.0, 4, 6.85), (9.06, 8.06, 0.14), M_TRIM, 0)
imp("shrub_02", (0, -17.2, 0), scale=1.0)
imp("shrub_02", (-4.4, -12, 0), rot=math.pi / 2, scale=0.9)
imp("shrub_02", (4.6, -11, 0), rot=-math.pi / 2, scale=0.8)
imp("island_tree_01", (-4.2, -16.0, 0), rot=0.4, scale=1.1)
imp("island_tree_01", (4.8, -15.5, 0), rot=2.1, scale=0.9)
for i, (x, y, r, sc_) in enumerate([(-9, -22, 0.3, 1.3), (0.5, -24, 1.7, 1.5), (9.5, -21, 2.9, 1.2), (-15, -14, 1.1, 1.2), (15, -13, 0.6, 1.3)]):
    imp("island_tree_01", (x, y, 0), rot=r, scale=sc_)
for i in range(16):
    imp("island_tree_01", (-36 + i * 4.8 + random.uniform(-1, 1), -34 - random.uniform(0, 8), 0), rot=random.uniform(0, 6.28), scale=random.uniform(1.2, 1.8))
# huizen in de verte: rij met zadeldaken
M_DAK = principled("Dakpannen", (0.12, 0.11, 0.11), 0.7)
for i in range(15):
    x = -63 + i * 9.0; h = random.uniform(5.6, 6.4); yy = -62
    box(f"Verte huis {i}", (x, yy, h / 2), (8.6, 9, h), M_BAKSTEEN, 0)
    for sy in (-1, 1):
        pl = box(f"Dakvlak {i}", (x, yy + sy * 2.35, h + 1.35), (8.9, 5.6, 0.15), M_DAK, 0)
        pl.rotation_euler.x = sy * math.radians(-29)
for x in (-9, -3, 3, 9):
    imp("shrub_02", (x, -19.0, 0), rot=random.uniform(-0.3, 0.3), scale=1.1)
for sx in (-1, 1):
    box(f"Buurschutting {sx}", (sx * 15.5, -9, 0.9), (0.05, 18, 1.8), M_HOUT, 0)
    box(f"Buurschutting achter {sx}", (sx * 10.8, -18, 0.9), (9.4, 0.05, 1.8), M_HOUT, 0)
for i, (x, y) in enumerate([(-4.0, -5.2), (3.8, -5.4)]):
    imp("potted_plant_01", (x, y, 0.02), rot=i)
imp("outdoor_table_chair_set_01", (-1.6, AY0 - 1.6, 0.02), rot=math.pi / 2)
for x in range(-5, 6):
    imp("grass_medium_01", (x * 1.1, -17.6 + random.uniform(-0.2, 0.2), 0), rot=random.uniform(0, 6.28), scale=0.9)

# ---------- dakterras inrichting ----------
def loungebank(c, L, D):
    """Lage buitenloungebank: donker frame met lichte kussens."""
    x, y, z = c
    def kussen(nm, cc, ss, r=0.04):
        o = box(nm, cc, ss, M_KUSSEN, 0)
        bv = o.modifiers.new("rond", "BEVEL"); bv.width = r; bv.segments = 5
        sub = o.modifiers.new("zacht", "SUBSURF"); sub.levels = 1; sub.render_levels = 2
        for pl in o.data.polygons: pl.use_smooth = True
        return o
    box("Bank frame", (x, y, z + 0.17), (L, D, 0.3), M_TRIM, 0.01)
    for sx in (-1, 1):
        box("Bank poot", (x + sx * (L / 2 - 0.05), y, z + 0.02), (0.06, D - 0.05, 0.04), M_TRIM, 0.004)
    n = 2
    for i in range(n):
        cx = x - L / 2 + 0.08 + (L - 0.16) / n * (i + 0.5)
        kussen(f"Zitkussen {i}", (cx, y - 0.06, z + 0.4), ((L - 0.16) / n - 0.01, D - 0.22, 0.16))
        kussen(f"Rugkussen {i}", (cx, y + D / 2 - 0.14, z + 0.62), ((L - 0.16) / n - 0.03, 0.18, 0.5), 0.07)
    box("Bank rug", (x, y + D / 2 - 0.03, z + 0.45), (L, 0.06, 0.6), M_TRIM, 0.008)
    for sx in (-1, 1):
        box("Bank arm", (x + sx * (L / 2 - 0.03), y, z + 0.4), (0.06, D, 0.5), M_TRIM, 0.008)

loungebank((-1.2, -0.72, TV), 2.3, 0.95)
imp("coffee_table_round_01", (0.0, -1.95, TV), scale=0.72)
imp("ceramic_vase_02", (0.15, -1.9, TV + 0.35))
imp("modern_arm_chair_01", (1.2, -2.1, TV), rot=math.radians(280))
imp("planter_box_02", (2.25, -0.45, TV), rot=0)
imp("shrub_04", (2.25, -0.45, TV + 0.38), scale=1.6)
imp("potted_plant_01", (-3.0, -0.6, TV), rot=1.0, scale=0.85)
box("Plaid", (-0.45, -0.85, TV + 0.47), (0.5, 0.6, 0.03), M_PLAID, 0.01)

# ---------- glasbalustrade: vloerprofiel op de terrasrand ----------
T = 0.01752; GH = 1.0
PROF_H, PROF_D = 0.11, 0.07
INSET = 0.12
def strook(name, a, b):
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; ang = math.atan2(d.y, d.x)
    p = box(name + " profiel", ((a + b) / 2).to_tuple(), (L + PROF_D * (0.0 if "zij" in name else 1.0), PROF_D, PROF_H), M_PROF, 0.004)
    p.location.z = TV + PROF_H / 2; p.rotation_euler.z = ang
    panels = max(1, round(L / 1.1)); seg = L / panels
    for i in range(panels):
        c = a + d.normalized() * (seg * (i + 0.5))
        g = box(f"{name} glas {i}", (c.x, c.y, TV + 0.04 + (GH - 0.04) / 2), (seg - 0.006, T, GH - 0.04), M_GLAS, 0.0015)
        g.rotation_euler.z = ang
        g.data.materials.append(M_RAND)
        for poly in g.data.polygons:
            if abs(poly.normal.y) < 0.5: poly.material_index = 1
X0, X1, Y0 = AX0 + INSET, AX1 - INSET, AY0 + INSET
strook("Rand achter", (X0, Y0, 0), (X1, Y0, 0))
strook("Rand zij links", (X0, Y0 + PROF_D / 2, 0), (X0, -0.05, 0))
strook("Rand zij rechts", (X1, Y0 + PROF_D / 2, 0), (X1, -0.05, 0))

# ---------- licht: schemering ----------
world = bpy.data.worlds.new("Schemer"); sc.world = world; world.use_nodes = True
wn = world.node_tree; tc = wn.nodes.new("ShaderNodeTexCoord"); sx = wn.nodes.new("ShaderNodeSeparateXYZ")
cr = wn.nodes.new("ShaderNodeValToRGB"); el = cr.color_ramp.elements
el[0].position = 0.0; el[0].color = (0.95, 0.42, 0.20, 1)
el[1].position = 1.0; el[1].color = (0.035, 0.075, 0.2, 1)
for p_, c_ in [(0.08, (0.80, 0.42, 0.28, 1)), (0.22, (0.36, 0.33, 0.42, 1)), (0.45, (0.13, 0.2, 0.38, 1))]:
    e_ = el.new(p_); e_.color = c_
wn.links.new(tc.outputs["Generated"], sx.inputs[0]); wn.links.new(sx.outputs[2], cr.inputs[0])
wn.links.new(cr.outputs[0], wn.nodes["Background"].inputs[0]); wn.nodes["Background"].inputs[1].default_value = 1.0
for o in bpy.data.objects:
    if o.type == "LIGHT": o.data.energy *= 2.2; o.data.color = (1.0, 0.68, 0.38); o.visible_transmission = False; o.visible_camera = False; o.visible_glossy = False
M_VLAM = principled("Kaars", (1.0, 0.8, 0.5), 0.5, **{"Emission Color": (1.0, 0.55, 0.2, 1), "Emission Strength": 40})
M_VLAM_LAMP = principled("Lampbol", (1.0, 0.9, 0.75), 0.4, **{"Emission Color": (1.0, 0.74, 0.46, 1), "Emission Strength": 5})
def lantaarn(x, y, rot, h=0.42, b=0.2, e=5):
    """Strakke zwarte lantaarn met glas en een brandende kaars."""
    k = 0.014; c_, s_ = math.cos(rot), math.sin(rot)
    def d(cx, cy, cz, sx, sy, sz, m, bev=0.002):
        o = box("Lantaarn", (x + cx * c_ - cy * s_, y + cx * s_ + cy * c_, TV + cz), (sx, sy, sz), m, bev); o.rotation_euler.z = rot
    d(0, 0, 0.012, b, b, 0.024, M_TRIM); d(0, 0, h, b, b, 0.02, M_TRIM)
    for i in (-1, 1):
        for j in (-1, 1): d(i * (b - k) / 2, j * (b - k) / 2, h / 2, k, k, h, M_TRIM)
    d(0, 0, h + 0.09, 0.09, 0.012, 0.012, M_TRIM)
    for i in (-1, 1): d(i * 0.04, 0, h + 0.05, 0.01, 0.01, 0.08, M_TRIM, 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.17, vertices=48, location=(x, y, TV + 0.11)); bpy.context.object.data.materials.append(M_WAS)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.013, location=(x, y, TV + 0.225)); v = bpy.context.object; v.scale = (1, 1, 2); v.data.materials.append(M_VLAM)
    bpy.ops.object.light_add(type="POINT", location=(x, y, TV + 0.27))
    l = bpy.context.object.data; l.energy = e; l.shadow_soft_size = 0.03; l.color = (1.0, 0.55, 0.22)
    o = bpy.context.object; o.visible_camera = False; o.visible_transmission = False; o.visible_glossy = False
M_WAS = principled("Was", (0.95, 0.85, 0.68), 0.5, **{"Emission Color": (1.0, 0.5, 0.18, 1), "Emission Strength": 1.4})
lantaarn(0.2, -3.55, 0.3); lantaarn(-3.0, -2.6, 1.2); lantaarn(2.45, -3.3, 0.8)
box("Lijst", (-0.3, 3.86, TV + 1.45), (1.3, 0.04, 0.85), M_KOZIJN, 0.002)
box("Doek", (-0.3, 3.835, TV + 1.45), (1.2, 0.01, 0.75), principled("Doek", (0.75, 0.7, 0.6), 0.9), 0)
box("Vlak a", (-0.5, 3.827, TV + 1.33), (0.55, 0.005, 0.36), principled("Vlak a", (0.22, 0.14, 0.09), 0.9), 0)
box("Vlak b", (-0.05, 3.824, TV + 1.55), (0.42, 0.005, 0.36), principled("Vlak b", (0.45, 0.3, 0.16), 0.9), 0)
for x in (-1.5, -0.9, -0.3):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, location=(x, AY0 + 2.0, 1.72)); bpy.context.object.data.materials.append(M_VLAM_LAMP)
    box("Snoer", (x, AY0 + 2.0, 2.3), (0.008, 0.008, 1.0), M_KOZIJN, 0)
# wandlampen naast de pui
for x in (-2.85, 1.65):
    box("Wandlamp", (x, -0.05, TV + 1.85), (0.09, 0.1, 0.22), M_TRIM, 0.004)
    for dz, r in ((0.16, math.pi), (-0.16, 0)):
        bpy.ops.object.light_add(type="SPOT", location=(x, -0.07, TV + 1.85 + dz), rotation=(r, 0, 0))
        l = bpy.context.object.data; l.energy = 45; l.spot_size = math.radians(75); l.spot_blend = 0.8; l.color = (1.0, 0.7, 0.4); l.shadow_soft_size = 0.03

# ---------- camera's ----------
SHOTS = {
    # hook: op het terras, rustig naar het glas toe, uitzicht over de tuin
    "A": (60, [((-3.0, -2.2, TV + 1.3), (0.8, -6.5, TV + 0.1), 24), ((-2.95, -3.0, TV + 1.25), (1.2, -7.2, TV + 0.0), 24)]),
    # vanuit de tuin: woning met dakterras, zijwaarts schuivend
    "B": (44, [((-5.2, -12.5, 1.6), (-0.2, -1.5, 3.2), 32), ((-3.2, -12.0, 1.6), (-0.2, -1.5, 3.25), 32)]),
    # detail: hoek van glas en profiel
    "C": (36, [((X1 - 0.85, Y0 - 0.55, TV + 0.55), (X1, Y0, TV + 0.25), 50), ((X1 - 0.6, Y0 - 0.7, TV + 0.5), (X1, Y0, TV + 0.25), 50)]),
    # zittend uitzicht vanaf de bank
    "D": (44, [((-1.75, -1.05, TV + 1.12), (-1.0, -9.0, TV - 0.4), 26), ((-1.35, -1.1, TV + 1.12), (-0.5, -9.0, TV - 0.4), 26)]),
    # van bovenaf, langzaam draaiend
    "E": (44, [((-4.2, -8.0, 11.5), (-0.3, -2.0, TV), 30), ((1.6, -9.0, 11.5), (-0.3, -2.0, TV), 30)]),
    # stilstaand beeld voor glas- en profielvarianten
    "F": (1, [((3.6, -7.6, 4.3), (-0.4, -2.3, TV + 0.5), 30)]),
}
SHOTS.update({
    "N1": (1, [((-5.6, -8.4, 4.9), (-0.1, -1.6, TV + 0.62), 34)]),
    "N1S": (1, [((-5.6, -8.4, 4.9), (-0.45, -1.6, TV + 0.75), 33)]),   # verhaal 9:16
    "N5": (1, [((-5.0, -7.2, 4.75), (0.2, -1.4, TV + 0.45), 36)]),
    "N2": (1, [((2.55, -3.0, TV + 1.45), (-2.2, -1.6, TV + 0.45), 20)]),
    "N3": (1, [((-1.0, -8.6, 4.6), (-0.4, -1.0, TV + 0.75), 32)]),
    "N4": (1, [((-3.2, -0.5, TV + 1.55), (1.6, -4.4, TV + 0.35), 20)]),
    "N6": (1, [((-4.6, -5.6, TV + 1.0), (0.6, -1.6, TV + 0.45), 30)]),   # hoek van het glas, op ooghoogte
})
nfr, keys = SHOTS[SHOT]
tgt = bpy.data.objects.new("Doel", None); sc.collection.objects.link(tgt)
cd = bpy.data.cameras.new("Cam"); cd.sensor_width = 36
cam = bpy.data.objects.new("Cam", cd); sc.collection.objects.link(cam); sc.camera = cam
tr = cam.constraints.new("TRACK_TO"); tr.target = tgt; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
cd.dof.use_dof = SHOT in ("C", "D", "A"); cd.dof.focus_object = tgt; cd.dof.aperture_fstop = 2.8 if SHOT == "C" else 5.6
if SHOT == "D": cd.dof.focus_object = None; cd.dof.focus_distance = 2.9
if SHOT == "A": cd.dof.focus_object = None; cd.dof.focus_distance = 2.2
for i, (cl, tl, lens) in enumerate(keys):
    f_ = 1 if i == 0 else nfr
    cam.location = cl; tgt.location = tl; cd.lens = lens
    cam.keyframe_insert("location", frame=f_); tgt.keyframe_insert("location", frame=f_); cd.keyframe_insert("lens", frame=f_)
for o in (cam, tgt, cd):
    ad = o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = "SINE"; k.easing = "EASE_IN_OUT"

# ---------- render ----------
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception: pass
sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.02
sc.cycles.max_bounces = 10; sc.cycles.transmission_bounces = 10; sc.cycles.glossy_bounces = 4
sc.cycles.diffuse_bounces = 3; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
sc.cycles.blur_glossy = 1.0; sc.cycles.sample_clamp_indirect = 8
sc.render.resolution_x, sc.render.resolution_y = RES; sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = 0.9
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
sc.frame_start, sc.frame_end = 1, nfr
a_, b_ = (1, nfr)
if FR:
    a_, b_ = [int(x) for x in FR.split("-")]
os.makedirs(OUT, exist_ok=True)
tag = ("" if GLAS == "helder" else "-" + GLAS) + ("" if PROFIEL_KLEUR == "zwart" else "-wit")
if "--render" in argv or "--frames" in argv:
    for f_ in range(a_, min(b_, nfr) + 1):
        sc.frame_set(f_)
        sc.render.filepath = os.path.join(OUT, f"{SHOT}{tag}_{f_:03d}.jpg")
        bpy.ops.render.render(write_still=True)
        print("frame", SHOT, f_, flush=True)
os._exit(0)
