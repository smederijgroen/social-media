# Vistamont: frameloze glasbalustrade langs een vide, versie 3: echte tuin achter de pui en staande fotostandpunten (recht, zonder vertekening).
# Fotorealistisch met Cycles, CC0-modellen en -texturen van Poly Haven (map assets/).
# Gebruik: python3.11 vistamont_vide3.py --shot A --frames 1-44 --res 1080 1090 --samples 64 --out map
#          (of in Blender: blender -b -P vistamont_vide3.py -- --shot A ...)
import bpy, math, os, sys, logging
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
GLAS = arg("--glas", default="helder")          # helder, grijs, brons, mat
PROFIEL_KLEUR = arg("--profiel", default="zwart")  # zwart of wit
RES = [int(x) for x in arg("--res", 2, ["1080", "1090"])]
SAMPLES = int(arg("--samples", default="64"))
OUT = arg("--out", default=os.path.join(HERE, "render"))
FR = arg("--frames", default=None)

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

def pbr(name, folder, size, rot=0.0, tint=None, rough_mul=1.0, sat=1.0):
    """Texturen uit assets/<folder>/textures, wereld-uv (box), size = meters per tegel."""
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
    dif = img("diff", True)
    if sat != 1.0:
        hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = sat
        nt.links.new(dif.outputs["Color"], hs.inputs["Color"]); dif = hs
    if tint:
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
        mix.inputs[0].default_value = 1; mix.inputs[7].default_value = (*tint, 1)
        nt.links.new(dif.outputs["Color"], mix.inputs[6]); nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    else:
        nt.links.new(dif.outputs["Color"], b.inputs["Base Color"])
    r = img("rough")
    if r is None:
        arm = img("arm")
        if arm:
            sep = nt.nodes.new("ShaderNodeSeparateColor"); nt.links.new(arm.outputs["Color"], sep.inputs[0])
            r = sep; rout = sep.outputs[1]
    else:
        rout = r.outputs["Color"]
    if r is not None:
        mt = nt.nodes.new("ShaderNodeMath"); mt.operation = "MULTIPLY"; mt.inputs[1].default_value = rough_mul
        nt.links.new(rout, mt.inputs[0]); nt.links.new(mt.outputs[0], b.inputs["Roughness"])
    n = img("nor_gl")
    if n:
        nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 0.5
        nt.links.new(n.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    return m

M_EIK = pbr("Eiken vloer", "laminate_floor_02", 2.4, rot=math.pi / 2, tint=(1.18, 1.12, 1.05), rough_mul=0.9, sat=0.75)
M_BETON = pbr("Eiken vloer beneden", "laminate_floor_02", 2.4, rot=math.pi / 2, tint=(1.18, 1.12, 1.05), rough_mul=0.9, sat=0.75)
M_STUC = principled("Stucwerk", (0.82, 0.81, 0.78), 0.85)
M_PLAFOND = principled("Plafond", (0.88, 0.87, 0.85), 0.9)
M_KOZIJN = principled("Kozijn", (0.025, 0.025, 0.027), 0.35, 0.7)
M_PROF = principled("Profiel", (0.02, 0.02, 0.022) if PROFIEL_KLEUR == "zwart" else (0.86, 0.86, 0.85), 0.3, 0.6)
M_KLEED = principled("Kleed", (0.62, 0.58, 0.52), 1.0)
M_EIKKAST = pbr("Eiken kast", "laminate_floor_02", 1.6, tint=(1.2, 1.1, 1.0))
M_SNOER = principled("Snoer", (0.02, 0.02, 0.02), 0.5)
M_BUITEN = principled("Buiten", (0.3, 0.42, 0.25), 0.9)

glas = {"helder": ((0.97, 0.99, 0.98), 0.0), "grijs": ((0.3, 0.31, 0.32), 0.0),
        "brons": ((0.62, 0.48, 0.36), 0.0), "mat": ((0.96, 0.98, 0.97), 0.28)}[GLAS]
M_GLAS = principled("Glas", glas[0], glas[1], **{"Transmission Weight": 1.0, "IOR": 1.52})
M_RAND = principled("Glasrand", (0.36, 0.58, 0.5), 0.05, **{"Transmission Weight": 0.85, "IOR": 1.52})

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

# ---------- woning ----------
# Benedenvloer z=0, verdiepingsvloer bovenkant z=2.9 (dikte 0.3), plafond z=5.6
X0, X1, Y0, Y1 = -4.0, 4.0, -4.6, 3.0
FL, FT, CE = 2.6, 2.9, 5.6
VX, VY = -1.6, 0.8            # vide: x > VX en y < VY (dubbele hoogte)

box("Benedenvloer", (0, (Y0 + Y1) / 2, -0.05), (X1 - X0, Y1 - Y0, 0.1), M_BETON, 0)
box("Plafond", (0, (Y0 + Y1) / 2, CE + 0.1), (X1 - X0, Y1 - Y0, 0.2), M_PLAFOND, 0)
# verdieping: achterstrook over de hele breedte + zijstrook links (L-vorm rond de vide)
box("Verdieping achter", (0, (VY + Y1) / 2, (FL + FT) / 2), (X1 - X0, Y1 - VY, FT - FL), M_STUC, 0.002)
box("Verdieping links", ((X0 + VX) / 2, (Y0 + VY) / 2, (FL + FT) / 2), (VX - X0, VY - Y0, FT - FL), M_STUC, 0.002)
box("Vloer boven achter", (0, (VY + Y1) / 2, FT + 0.008), (X1 - X0, Y1 - VY, 0.016), M_EIK, 0)
box("Vloer boven links", ((X0 + VX) / 2, (Y0 + VY) / 2, FT + 0.008), (VX - X0, VY - Y0, 0.016), M_EIK, 0)

wall_r = box("Muur rechts", (X1 + 0.15, (Y0 + Y1) / 2, CE / 2), (0.3, Y1 - Y0 + 0.6, CE + 0.4), M_STUC, 0)
wall_b = box("Muur achter", (0, Y1 + 0.15, CE / 2), (X1 - X0 + 0.6, 0.3, CE + 0.4), M_STUC, 0)
wall_l = box("Muur links", (X0 - 0.15, (Y0 + Y1) / 2, CE / 2), (0.3, Y1 - Y0 + 0.6, CE + 0.4), M_STUC, 0)
wall_f = box("Muur voor", (0, Y0 - 0.15, CE / 2), (X1 - X0 + 0.6, 0.3, CE + 0.4), M_STUC, 0)

# hoge glazen pui in de rechtermuur over twee verdiepingen
WY0, WY1, WZ0, WZ1 = -3.6, 0.4, 0.05, 5.35
cut(wall_r, (X1 + 0.15, (WY0 + WY1) / 2, (WZ0 + WZ1) / 2), (0.6, WY1 - WY0, WZ1 - WZ0))
for i, yy in enumerate([WY0 + 0.03, WY0 + (WY1 - WY0) / 3, WY0 + 2 * (WY1 - WY0) / 3, WY1 - 0.03]):
    box(f"Stijl {i}", (X1 + 0.05, yy, (WZ0 + WZ1) / 2), (0.08, 0.06, WZ1 - WZ0), M_KOZIJN)
for i, zz in enumerate([WZ0 + 0.03, FT + 0.05, WZ1 - 0.03]):
    box(f"Regel {i}", (X1 + 0.05, (WY0 + WY1) / 2, zz), (0.08, WY1 - WY0, 0.06), M_KOZIJN)
# raam boven in de achtermuur
cut(wall_b, (-2.4, Y1 + 0.15, FT + 1.35), (1.6, 0.6, 1.9))
box("Raamkozijn boven", (-2.4, Y1 + 0.05, FT + 1.35), (1.64, 0.06, 0.05), M_KOZIJN)
# buitengroen zodat je door de pui niet in het niets kijkt
M_GRAS = pbr("Gazon", "aerial_grass_rock", 4.0, tint=(0.36, 0.62, 0.3), sat=0.9)
M_HEK = pbr("Schutting", "wood_planks_grey", 1.6, rot=math.pi / 2, tint=(0.42, 0.4, 0.38))
box("Gazon", (X1 + 25.3, -1.6, -0.06), (50, 90, 0.1), M_GRAS, 0)
box("Schutting", (X1 + 15, -1.6, 0.9), (0.05, 44, 1.8), M_HEK, 0)

# plinten
for nm_, c, s in [("Plint achter", (0, VY - 0.005, 0.04), (X1 - X0, 0.012, 0.08))]:
    pass

# ---------- glasbalustrade: zijkantmontage op de vloerrand, L-vorm ----------
T = 0.01752                  # gelaagd 2x8 mm + folie
GH = 1.0                     # hoogte boven de afgewerkte vloer
PROF_H, PROF_D = 0.13, 0.05
def strook(name, a, b, normal):
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; ang = math.atan2(d.y, d.x)
    n = Vector(normal)
    pc = (a + b) / 2 + n * (PROF_D / 2)
    p = box(name + " profiel", (pc.x, pc.y, FT - 0.03 - PROF_H / 2), (L + (PROF_D if True else 0), PROF_D, PROF_H), M_PROF, 0.004)
    p.rotation_euler.z = ang
    # afdekkap en schroefkoppen suggereren het zijkantprofiel
    k = int(L / 0.4)
    gz0 = FT - 0.03 - PROF_H + 0.035
    panels = max(1, round(L / 1.2)); seg = L / panels
    for i in range(panels):
        c = a + d.normalized() * (seg * (i + 0.5)) + n * (PROF_D * 0.55)
        g = box(f"{name} glas {i}", (c.x, c.y, (gz0 + FT + GH) / 2), (seg - 0.004, T, FT + GH - gz0), M_GLAS, 0.0015)
        g.rotation_euler.z = ang
        g.data.materials.append(M_RAND)
        for poly in g.data.polygons:
            if abs(poly.normal.y) < 0.5: poly.material_index = 1
strook("Rand achter", (VX, VY, 0), (X1 - 0.004, VY, 0), (0, -1, 0))
strook("Rand links", (VX, Y0 + 0.004, 0), (VX, VY, 0), (1, 0, 0))

# ---------- meubels (Poly Haven, CC0) ----------
def imp(slug, loc, rot=0.0, keep=None, scale=1.0):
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
    return root

def bank(c, L, D, m):
    """Moderne bank, opgebouwd uit afgeronde kussens."""
    x, y, z = c
    def kussen(nm, cc, ss, r=0.035):
        o = box(nm, cc, ss, m, 0)
        bv = o.modifiers.new("rond", "BEVEL"); bv.width = r; bv.segments = 5
        sub = o.modifiers.new("zacht", "SUBSURF"); sub.levels = 1; sub.render_levels = 2
        bpy.ops.object.shade_smooth()
        return o
    box("Bank voet", (x, y, z + 0.05), (L - 0.1, D - 0.1, 0.06), M_KOZIJN, 0.005)
    kussen("Bank zitting", (x, y + 0.02, z + 0.22), (L, D, 0.24), 0.04)
    arm = 0.2
    for i in range(2):
        cx = x - L / 2 + (L - 2 * arm) / 4 + arm + i * (L - 2 * arm) / 2
        kussen(f"Zitkussen {i}", (cx, y - 0.06, z + 0.42), ((L - 2 * arm) / 2 - 0.01, D - 0.28, 0.16), 0.05)
        kussen(f"Rugkussen {i}", (cx, y + D / 2 - 0.17, z + 0.62), ((L - 2 * arm) / 2 - 0.02, 0.2, 0.44), 0.07)
    for sx in (-1, 1):
        kussen("Arm", (x + sx * (L / 2 - arm / 2), y + 0.02, z + 0.4), (arm, D, 0.36), 0.05)

# tuin achter de pui
import random
random.seed(4)
_t = {}
def plant(slug, x, y, rot, sc_):
    if slug not in _t:
        _t[slug] = imp(slug, (x, y, 0), rot=rot, scale=sc_); return
    root = bpy.data.objects.new(slug + " kopie", None); sc.collection.objects.link(root)
    for o in _t[slug].children:
        n = o.copy(); sc.collection.objects.link(n); n.parent = root
    root.location = (x, y, 0); root.rotation_euler.z = rot; root.scale = (sc_,) * 3
for i in range(9): plant("shrub_02", X1 + 13.6 + random.uniform(-.4, .4), -18 + i * 4, math.pi / 2 + random.uniform(-.3, .3), random.uniform(.9, 1.2))
for x, y in [(11, -8), (12, 5), (17.5, -13), (18, -3), (19, 3), (18, 11), (24, -18), (25, -8), (26, 1), (25, 9), (24, 18)]:
    plant("island_tree_01", X1 + x, y, random.uniform(0, 6.2), random.uniform(1.1, 1.6))

for i in range(22):
    plant("island_tree_01", X1 + random.uniform(34, 46), -42 + i * 4.2, random.uniform(0, 6.2), random.uniform(1.5, 2.2))
for i in range(10): plant("shrub_02", X1 + 8.5 + random.uniform(-.3, .3), 3 + i * 1.6, random.uniform(0, 6.2), random.uniform(.6, .9))

# beneden in de vide
box("Kleed", (1.3, -1.7, 0.006), (2.6, 1.9, 0.012), M_KLEED, 0.004)
bank((1.3, -0.25, 0), 2.6, 0.98, principled("Stof bank", (0.24, 0.25, 0.23), 0.95, **{"Sheen Weight": 0.6}))
imp("modern_coffee_table_01", (1.3, -1.65, 0), rot=math.pi / 2)
imp("ceramic_vase_01", (1.15, -1.6, 0.39), scale=0.7)
imp("mid_century_lounge_chair", (3.05, -2.55, 0), rot=math.radians(-117))
imp("pachira_aquatica_01", (3.45 + 2.31 - 0.5, -0.2, 0), keep=["_a"])
imp("potted_plant_02", (-0.9, -3.9, 0))
# hanglamp vanaf het hoge plafond
imp("modern_ceiling_lamp_01", (1.3, -1.65, 3.3))
bpy.ops.mesh.primitive_cylinder_add(radius=0.004, depth=CE - 3.3 - 0.95 - 0.2 + 0.2, location=(1.3, -1.65, (CE + 3.3 + 0.95) / 2))
bpy.context.object.data.materials.append(M_SNOER)
# lage kast onder de verdieping
box("Dressoir", (2.2, 2.75, 0.32), (2.4, 0.45, 0.64), M_EIKKAST)
# boven
imp("side_table_01", (0.2, 1.55, FT))
imp("potted_plant_02", (2.6, 1.55, FT), rot=0.6)
imp("mid_century_lounge_chair", (-2.35, 1.85, FT + 0.02), rot=math.radians(35))
bpy.ops.mesh.primitive_cylinder_add(radius=0.95, depth=0.014, vertices=96, location=(-2.35, 1.75, FT + 0.022))
bpy.context.object.data.materials.append(principled("Kleed boven", (0.5, 0.47, 0.42), 1.0, **{"Sheen Weight": 0.5}))
# wandpaneel: lijst met rustig abstract vlak
box("Lijst", (1.15, Y1 - 0.02, FT + 1.5), (1.3, 0.04, 0.95), M_KOZIJN, 0.002)
box("Doek", (1.15, Y1 - 0.043, FT + 1.5), (1.25, 0.01, 0.9), principled("Doek", (0.72, 0.67, 0.58), 0.9), 0)
box("Vlak a", (0.95, Y1 - 0.05, FT + 1.34), (0.62, 0.006, 0.42), principled("Vlak a", (0.28, 0.2, 0.13), 0.9), 0)
box("Vlak b", (1.4, Y1 - 0.053, FT + 1.62), (0.44, 0.006, 0.4), principled("Vlak b", (0.5, 0.38, 0.22), 0.9), 0)
imp("ceramic_vase_01", (0.2, 1.55, FT + 0.55))

# ---------- licht ----------
world = bpy.data.worlds.new("Lucht"); sc.world = world; world.use_nodes = True
env = world.node_tree.nodes.new("ShaderNodeTexEnvironment")
env.image = bpy.data.images.load(os.path.join(TEX, "kloofendal_48d_partly_cloudy_puresky_2k.hdr"))
mp = world.node_tree.nodes.new("ShaderNodeMapping"); tc = world.node_tree.nodes.new("ShaderNodeTexCoord")
mp.inputs["Rotation"].default_value = (0, 0, math.radians(90))
world.node_tree.links.new(tc.outputs["Generated"], mp.inputs[0]); world.node_tree.links.new(mp.outputs[0], env.inputs[0])
world.node_tree.links.new(env.outputs[0], world.node_tree.nodes["Background"].inputs[0])
world.node_tree.nodes["Background"].inputs[1].default_value = 1.6
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(52), 0, math.radians(108)))
sun = bpy.context.object.data; sun.energy = 6.0; sun.angle = math.radians(1.5); sun.color = (1.0, 0.95, 0.88)
# portals in de raamopeningen: sneller schoon licht binnen
def portal(loc, rot, sx, sy):
    bpy.ops.object.light_add(type="AREA", location=loc, rotation=rot)
    l = bpy.context.object.data; l.shape = "RECTANGLE"; l.size = sx; l.size_y = sy; l.cycles.is_portal = True
portal((X1 + 0.02, (WY0 + WY1) / 2, (WZ0 + WZ1) / 2), (0, math.radians(-90), 0), WZ1 - WZ0, WY1 - WY0)
portal((-2.4, Y1 + 0.02, FT + 1.35), (math.radians(90), 0, 0), 1.6, 1.9)
# zachte invulling vanaf de camerakant (onzichtbaar)
bpy.ops.object.light_add(type="AREA", location=(0.5, -4.4, 3.2), rotation=(math.radians(-90), 0, 0))
f = bpy.context.object; f.data.energy = 220; f.data.size = 5; f.data.color = (1, 0.97, 0.93); f.visible_camera = False

# ---------- camera's ----------
SHOTS = {
    # naam: frames, keyframes [(camera, doel, lens)], scherpte-afstand volgt het doel
    "A": (44, [((2.6, -4.3, 1.5), (-0.6, 0.8, 3.1), 20), ((2.1, -3.6, 1.6), (-0.9, 0.8, 3.2), 20)]),
    "B": (30, [((-3.3, 2.0, 4.35), (2.4, 0.6, 2.6), 22), ((-2.5, 1.9, 4.3), (2.8, 0.5, 2.4), 22)]),
    "C": (22, [((2.9, 1.2, 4.05), (0.2, 0.8, 3.75), 35), ((2.6, 1.2, 4.0), (-0.1, 0.8, 3.72), 35)]),
    "D": (22, [((0.5, 1.45, 4.55), (1.3, -1.5, 0.4), 24), ((1.3, 1.45, 4.5), (1.6, -1.6, 0.4), 24)]),
    "E": (30, [((3.7, -4.35, 1.6), (-1.2, 1.4, 3.3), 16), ((3.5, -4.35, 1.75), (-0.9, 1.6, 3.4), 16)]),
    "F": (1, [((-3.0, -4.2, 4.5), (-0.8, -0.4, 3.0), 22)]),
    "G": (22, [((2.2, 2.2, 4.6), (-1.6, -0.6, 3.2), 20), ((1.6, 2.25, 4.6), (-1.6, -1.2, 3.2), 20)]),
}
SHOTS.update({
    "P1": (1, [((-3.1, 2.35, 4.45), (1.6, -1.2, 4.45), 23)]),
    "P2": (1, [((-2.75, -4.1, 4.5), (0.65, 0.6, 4.5), 24)]),
    "P5": (1, [((-2.75, -4.1, 4.5), (0.95, 0.6, 4.5), 21)]),
    "P3": (1, [((0.2, 2.6, 4.4), (2.2, -2.2, 4.4), 23)]),
    "P6": (1, [((3.0, 1.75, 4.55), (-1.6, -0.7, 3.6), 21)]),
    "P4": (1, [((3.3, -4.3, 1.5), (-0.5, 0.9, 1.5), 22)]),
})
nfr, keys = SHOTS[SHOT]
tgt = bpy.data.objects.new("Doel", None); sc.collection.objects.link(tgt)
cd = bpy.data.cameras.new("Cam"); cd.sensor_width = 36
cam = bpy.data.objects.new("Cam", cd); sc.collection.objects.link(cam); sc.camera = cam
tr = cam.constraints.new("TRACK_TO"); tr.target = tgt; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
if SHOT.startswith("P"): cd.shift_y = 0.2 if SHOT == "P4" else -0.16
cd.dof.use_dof = not SHOT.startswith("P"); cd.dof.focus_object = tgt; cd.dof.aperture_fstop = 4.0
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
sc.cycles.diffuse_bounces = 4; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
sc.cycles.blur_glossy = 1.0; sc.cycles.sample_clamp_indirect = 8
sc.render.resolution_x, sc.render.resolution_y = RES; sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = 1.0 if SHOT.startswith("P") else 1.1
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
sc.frame_start, sc.frame_end = 1, nfr
a_, b_ = (1, nfr)
if FR:
    a_, b_ = [int(x) for x in FR.split("-")]
os.makedirs(OUT, exist_ok=True)
if "--render" in argv or "--frames" in argv:
    for f_ in range(a_, min(b_, nfr) + 1):
        sc.frame_set(f_)
        sc.render.filepath = os.path.join(OUT, f"{SHOT}{'' if GLAS == 'helder' else '-' + GLAS}_{f_:03d}.jpg")
        bpy.ops.render.render(write_still=True)
        print("frame", SHOT, f_, flush=True)

os._exit(0)
