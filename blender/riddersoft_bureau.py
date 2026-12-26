# RidderSoft-reel "Compleet opnieuw beginnen?": bureau met laptop en telefoon, avondzon door het raam. Cycles.
# Modellen en texturen: Poly Haven (CC0, map assets/ en tex/); laptop, telefoon, mok en schrift zijn hier gebouwd.
# Gebruik: python riddersoft_bureau.py --beelden 0-749 --res 1080 1920 --samples 48 --laptop map --telefoon map --out map
#          python riddersoft_bureau.py --product vaas --out map      (productfoto's voor op het scherm)
import bpy, math, os, sys, bisect
from mathutils import Vector, Matrix, Euler
HERE = os.path.dirname(os.path.abspath(__file__)); A = HERE + "/assets"; TEX = HERE + "/tex"
av = sys.argv[1:]
def arg(n, d=None, k=1):
    if n in av: i = av.index(n); return av[i+1] if k == 1 else av[i+1:i+1+k]
    return d
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; D = bpy.data
FONT = arg("--letter")

def mat(n, c, r=.5, m=0, **kw):
    x = D.materials.new(n); x.use_nodes = True; b = x.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = m
    for k, v in kw.items(): b.inputs[k.replace("_", " ")].default_value = v
    return x
def pbr(n, dif, ro, no, maat, rot=0, tint=None, nstr=.4, rmul=1, sat=1):
    x = D.materials.new(n); x.use_nodes = True; t = x.node_tree; b = t.nodes["Principled BSDF"]
    tc = t.nodes.new("ShaderNodeTexCoord"); mp = t.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1/maat,)*3; mp.inputs["Rotation"].default_value = rot if isinstance(rot, tuple) else (0, 0, rot)
    t.links.new(tc.outputs["Object"], mp.inputs[0])
    def im(p, kleur):
        i = t.nodes.new("ShaderNodeTexImage"); i.image = D.images.load(p); i.projection = "BOX"; i.projection_blend = .1
        if not kleur: i.image.colorspace_settings.name = "Non-Color"
        t.links.new(mp.outputs[0], i.inputs[0]); return i.outputs[0]
    hs = t.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = sat; t.links.new(im(dif, 1), hs.inputs["Color"]); uit = hs.outputs[0]
    if tint:
        g = t.nodes.new("ShaderNodeMix"); g.data_type = "RGBA"; g.blend_type = "MULTIPLY"; g.inputs[0].default_value = 1; g.inputs[7].default_value = (*tint, 1); t.links.new(uit, g.inputs[6]); uit = g.outputs[2]
    t.links.new(uit, b.inputs["Base Color"])
    mu = t.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = rmul; t.links.new(im(ro, 0), mu.inputs[0]); t.links.new(mu.outputs[0], b.inputs["Roughness"])
    nm = t.nodes.new("ShaderNodeNormalMap"); nm.inputs[0].default_value = nstr; t.links.new(im(no, 0), nm.inputs[1]); t.links.new(nm.outputs[0], b.inputs["Normal"])
    return x
def obj(n, me, m, ouder=None):
    o = D.objects.new(n, me); sc.collection.objects.link(o)
    if m: me.materials.clear(); me.materials.append(m)
    if ouder: o.parent = ouder
    return o
def doos(n, x, y, z, m, ouder=None, bev=.001, seg=3):
    me = D.meshes.new(n); h = (x/2, y/2, z/2)
    v = [(a*h[0], b*h[1], c*h[2]) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    me.from_pydata(v, [], [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    o = obj(n, me, m, ouder)
    if bev: b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = seg; b.limit_method = "NONE"; [setattr(p, "use_smooth", True) for p in me.polygons]
    return o
def plaat(n, w, h, r, d, m, ouder=None, bev=.0006):
    """Afgeronde rechthoek in xy, dikte d (z van 0 tot d)."""
    c = D.curves.new(n, "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = max(d/2 - bev, 0); c.bevel_depth = bev; c.bevel_resolution = 3
    s = c.splines.new("POLY"); P = []
    for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        for i in range(13): a = math.radians(a0 + i*7.5); P.append((cx+r*math.cos(a), cy+r*math.sin(a), 0, 1))
    s.points.add(len(P)-1); [setattr(s.points[i], "co", p) for i, p in enumerate(P)]; s.use_cyclic_u = True
    o = D.objects.new(n, c); c.materials.append(m); t = D.objects.new(n + "_k", None)
    sc.collection.objects.link(o)
    if ouder: o.parent = ouder
    o.location.z = d/2; return o
def scherm(n, w, h, r, ouder):
    """Beeldvlak met uv, hoeken afgerond."""
    P = []
    for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        for i in range(9): a = math.radians(a0 + i*11.25); P.append((cx+r*math.cos(a), cy+r*math.sin(a), 0))
    me = D.meshes.new(n); me.from_pydata(P, [], [tuple(range(len(P)))]); uv = me.uv_layers.new()
    for l in me.loops: p = P[l.vertex_index]; uv.data[l.index].uv = (p[0]/w+.5, p[1]/h+.5)
    x = D.materials.new(n); x.use_nodes = True; t = x.node_tree; b = t.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (.004, .004, .005, 1); b.inputs["Roughness"].default_value = .22; b.inputs["Specular IOR Level"].default_value = .25
    i = t.nodes.new("ShaderNodeTexImage"); i.extension = "EXTEND"; t.links.new(i.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = .78
    return obj(n, me, x, ouder), i, b
def model(naam, loc, hoogte, rz=0):
    voor = set(D.objects); bpy.ops.import_scene.gltf(filepath=f"{A}/{naam}/{naam}.gltf"); nieuw = [o for o in D.objects if o not in voor]
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in nieuw if o.type == "MESH" for c in o.bound_box]
    lo = Vector(min(p[i] for p in pts) for i in range(3)); hi = Vector(max(p[i] for p in pts) for i in range(3)); s = hoogte/(hi.z-lo.z)
    e = D.objects.new(naam, None); sc.collection.objects.link(e); mid = Vector(((lo.x+hi.x)/2, (lo.y+hi.y)/2, lo.z))
    for o in nieuw:
        if o.parent is None: o.parent = e; o.matrix_parent_inverse = Matrix.Translation(-mid)
    e.scale = (s,)*3; e.location = loc; e.rotation_euler.z = math.radians(rz); return e
def draai(n, prof, m, loc, seg=64):
    v, f = [], []; k = len(prof)
    for i in range(seg):
        a = 2*math.pi*i/seg; v += [(r*math.cos(a), r*math.sin(a), z) for r, z in prof]
    for i in range(seg):
        for j in range(k-1): a = i*k+j; b = ((i+1) % seg)*k+j; f.append((a, b, b+1, a+1))
    me = D.meshes.new(n); me.from_pydata(v, [], f); [setattr(p, "use_smooth", True) for p in me.polygons]; o = obj(n, me, m); o.location = loc; return o

pleister = pbr("Muur", TEX+"/painted_plaster_wall_diff_2k.jpg", TEX+"/painted_plaster_wall_rough_2k.jpg", TEX+"/painted_plaster_wall_nor_gl_2k.jpg", 1.6, tint=(.98, .93, .86), nstr=.5, sat=.35)
H = TEX + "/"; LF = f"{A}/laminate_floor_02/textures/"; lf = {k: LF + [f for f in os.listdir(LF) if k in f][0] for k in ("diff", "rough" if any("rough" in f for f in os.listdir(LF)) else "arm", "nor")}
hout = pbr("Eiken blad", lf["diff"], lf.get("rough", lf.get("arm")), lf["nor"], 1.9, rot=0, tint=(1.0, .86, .70), nstr=.25, rmul=1.0)
alu = mat("Aluminium", (.55, .56, .58), .32, 1); aluD = mat("Aluminium donker", (.18, .19, .2), .4, 1)
zwart = mat("Toets", (.018, .019, .021), .5); rand = mat("Schermrand", (.006, .006, .007), .15); wit = mat("Opdruk", (.75, .75, .75), .6)
keram = mat("Keramiek", (.80, .76, .70), .28, Coat_Weight=.35); koffie = mat("Koffie", (.035, .014, .006), .08); papier = mat("Papier", (.86, .83, .77), .8); linnen = mat("Kaft", (.38, .11, .055), .7)

def zon(sterk=5.0, hoek=(56, 0, -52), kleur=(1, .80, .58)):
    l = D.lights.new("Zon", "SUN"); l.energy = sterk; l.angle = math.radians(.9); l.color = kleur; o = D.objects.new("Zon", l); sc.collection.objects.link(o); o.rotation_euler = [math.radians(a) for a in hoek]; return o
def vlak(n, loc, naar, w, h, watt, kleur=(1, 1, 1)):
    l = D.lights.new(n, "AREA"); l.shape = "RECTANGLE"; l.size = w; l.size_y = h; l.energy = watt; l.color = kleur; o = D.objects.new(n, l); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(naar)-Vector(loc)).to_track_quat("-Z", "Y").to_euler(); o.visible_camera = False; return o
def wereld(k=(.80, .87, 1.0), s=.35):
    w = D.worlds.new("w"); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (*k, 1); b.inputs[1].default_value = s

cam = D.objects.new("Camera", D.cameras.new("Camera")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_fit = "HORIZONTAL"; cam.data.sensor_width = 24; cam.data.clip_start = .004
def kijk(p, naar, mm, f=0, scherp=None):
    cam.location = p; cam.rotation_euler = (Vector(naar)-Vector(p)).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = mm
    cam.data.dof.use_dof = f > 0
    if f: cam.data.dof.aperture_fstop = f; cam.data.dof.focus_distance = (Vector(scherp or naar)-Vector(p)).length
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(arg("--samples", 48)); sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03
sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPENIMAGEDENOISE"; sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 3; sc.cycles.transmission_bounces = 4; sc.cycles.transparent_max_bounces = 8
sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.sample_clamp_indirect = 4
r.use_persistent_data = True; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 95; r.resolution_percentage = 100
sc.view_settings.view_transform = "Khronos PBR Neutral"; sc.view_settings.exposure = .38
uit = os.path.abspath(arg("--out", "render")); os.makedirs(uit, exist_ok=True)

P = arg("--product")
if P:   # productfoto's: echte 3D-voorwerpen op een rustige achtergrond
    kl = {"vaas": (.62, .66, .70), "lantaarn": (.80, .58, .44), "plant": (.72, .71, .62), "stoel": (.80, .72, .60)}[P]; bg = mat("Decor", kl, .9)
    me = D.meshes.new("d"); n = 14; pr = [(-3, 0)] + [(1.2+.6*math.sin(i/n*math.pi/2), .6-.6*math.cos(i/n*math.pi/2)) for i in range(n+1)] + [(1.8, 4)]
    me.from_pydata([(x, y, z) for x in (-5, 5) for y, z in pr], [], [(i, i+1, i+1+len(pr), i+len(pr)) for i in range(len(pr)-1)]); [setattr(p, "use_smooth", True) for p in me.polygons]; obj("Decor", me, bg)
    nm, hh = {"vaas": ("ceramic_vase_01", .95), "lantaarn": ("wooden_lantern_01", .95), "plant": ("potted_plant_01", 1.05), "stoel": ("mid_century_lounge_chair", 1.0)}[P]
    model(nm, (0, 0, 0), hh, 25); wereld(s=.6); zon(3.2, (48, 0, -48)); vlak("v", (-2, -2, 2.2), (0, 0, .4), 2, 2, 60)
    kijk((0, -4.2, 1.05), (0, 0, .5), 62 if P != "stoel" else 52); r.resolution_x, r.resolution_y = (900, 760); r.filepath = f"{uit}/{P}.jpg"; bpy.ops.render.render(write_still=True); sys.exit()

# ---------- kamer ----------
o = doos("Muur", 6, .1, 4, pleister, bev=0); o.location = (0, .62, 1.5)
o = doos("Blad", 2.6, 1.5, .035, hout, bev=.004); o.location = (0, -.18, -.0175)
wereld(s=.42); zon()
vlak("Hemel", (-2.2, -1.6, 1.7), (0, .2, .1), 1.8, 1.6, 42, (.86, .92, 1)); vlak("Voor", (.7, -1.9, 1.5), (0, 0, .1), 1.4, 1, 13, (1, .95, .9))
# raam: roeden tussen zon en muur geven het raamlicht
zd = Euler([math.radians(a) for a in (56, 0, -52)]).to_matrix() @ Vector((0, 0, 1)); rm = D.objects.new("Raam", None); sc.collection.objects.link(rm); rm.location = Vector((.05, .57, .42)) + zd*1.9; rm.rotation_euler = zd.to_track_quat("Z", "Y").to_euler()
for i, (x, y, w, h) in enumerate([(0, 1.45, 5, 2.1), (0, -1.55, 5, 2.1), (-1.75, 0, 2.6, 3), (1.75, 0, 2.6, 3), (0, 0, .035, 1.2), (0, .02, 1.2, .03), (.24, 0, .012, 1.2), (-.24, 0, .012, 1.2)]):
    b = doos(f"Raam{i}", w, h, .02, zwart, rm, bev=0); b.location = (x, y, 0); b.visible_camera = False; b.visible_diffuse = False; b.visible_glossy = False
# ---------- laptop ----------
lap = D.objects.new("Laptop", None); sc.collection.objects.link(lap); lap.location = (-.03, .02, .002)
W, DP = .332, .228
plaat("Onderkant", W, DP, .012, .0115, alu, lap, .0016)
k = plaat("Toetsvak", .283, .108, .004, .0004, aluD, lap, .0001); k.location = (0, .040, .01135)
tp = plaat("Trackpad", .128, .078, .006, .0004, mat("Trackpad", (.50, .51, .53), .38, 1), lap, .0001); tp.location = (0, -.066, .0114)
rijen = [["esc"]+[f"F{i}" for i in range(1, 13)]+[""], list("`1234567890-=")+["delete"], ["tab"]+list("QWERTYUIOP[]\\"), ["caps"]+list("ASDFGHJKL;'")+["enter"], ["shift"]+list("ZXCVBNM,./")+["shift"], ["fn", "ctrl", "alt", "cmd", " ", "cmd", "alt", "<", "v", ">"]]
br = {"delete": 1.55, "tab": 1.55, "caps": 1.8, "enter": 1.85, "shift": 2.42, " ": 5.35, "cmd": 1.25}
vont = D.fonts.load(FONT) if FONT else None; DEL = None; y = .0885
for ri, rij in enumerate(rijen):
    hh = .0095 if ri == 0 else .0150; tot = sum(br.get(t, 1) for t in rij); u = .279/tot; x = -.1395
    for t in rij:
        w = br.get(t, 1)*u; c = D.objects.new("K_"+t, None); sc.collection.objects.link(c); c.parent = lap; c.location = (x+w/2, y-hh/2, .0124)
        doos("T_"+t, w-.0028, hh-.0006, .0016, zwart, c, .0007, 2)
        if t.strip():
            tx = D.curves.new("L", "FONT"); tx.body = {"delete": "delete", "enter": "enter"}.get(t, t); tx.size = .0048 if len(t) == 1 else .0031; tx.align_x = "CENTER"; tx.align_y = "CENTER"; tx.extrude = 0
            if vont: tx.font = vont
            l = D.objects.new("L_"+t, tx); tx.materials.append(wit); sc.collection.objects.link(l); l.parent = c; l.location = (0, 0, .00088)
        if t == "delete": DEL = c
        x += w
    y -= hh + .0030
kl = D.objects.new("Klep", None); sc.collection.objects.link(kl); kl.parent = lap; kl.location = (0, DP/2-.004, .0118); kl.rotation_euler.x = math.radians(108)   # 0 = dicht, plat naar voren
SH = .222
p = plaat("Deksel", W, SH, .012, .0052, alu, kl, .0014); p.location = (0, SH/2, -.0052/2-.0004)
p = plaat("Glas", W-.003, SH-.003, .011, .0006, rand, kl, .0002); p.location = (0, SH/2, .0000)
sl, IL, BL = scherm("LaptopBeeld", .318, .19875, .005, kl); sl.location = (0, SH/2+.003, .0007)
sch = doos("Scharnier", .23, .008, .008, aluD, lap, .003); sch.location = (0, DP/2-.001, .0085)
# ---------- telefoon op standaard ----------
tel = D.objects.new("Telefoon", None); sc.collection.objects.link(tel); tel.location = (.212, -.115, .012); tel.rotation_euler = (math.radians(70), 0, math.radians(-13))
TW, TH = .0735, .152
b = plaat("TelRand", TW, TH, .0115, .0082, mat("Titaan", (.10, .105, .115), .3, 1), tel, .0016); b.location = (0, TH/2, -.0041)
b = plaat("TelGlas", TW-.0022, TH-.0022, .0106, .0005, rand, tel, .0002); b.location = (0, TH/2, .00005)
st, IT, BT = scherm("TelBeeld", .0692, .1458, .0088, tel); st.location = (0, TH/2, .0005)
eik = mat("Standaard", (.32, .17, .08), .5)
TELDELEN = [tel]
s = doos("Standaard", .062, .062, .014, eik, bev=.003); s.location = (.219, -.088, .007); s.rotation_euler.z = math.radians(-13); TELDELEN.append(s)
s = doos("Steun", .05, .010, .085, eik, bev=.003); s.parent = tel; s.location = (0, .045, -.016); s.rotation_euler.x = math.radians(90)
# ---------- spullen ----------
model("potted_plant_01", (-.40, .33, 0), .46, 40); model("ceramic_vase_01", (.40, .36, 0), .25, 10)
mk = [(0, .003), (.034, .003), (.038, .007), (.0405, .03), (.041, .088), (.0402, .0905), (.0385, .089), (.0375, .03), (.034, .010), (0, .009)]
draai("Mok", mk, keram, (.345, .115, 0)); draai("Koffie", [(0, .074), (.0382, .074)], koffie, (.345, .115, 0))
me = D.curves.new("Oor", "CURVE"); me.dimensions = "3D"; me.bevel_depth = .0055; me.bevel_resolution = 6; s = me.splines.new("BEZIER"); s.bezier_points.add(2)
for bp, co in zip(s.bezier_points, [(.039, 0, .074), (.070, 0, .046), (.038, 0, .020)]): bp.co = co; bp.handle_left_type = bp.handle_right_type = "AUTO"
oo = D.objects.new("Oor", me); me.materials.append(keram); sc.collection.objects.link(oo); oo.location = (.345, .115, 0); oo.rotation_euler.z = math.radians(-35)
bk = D.objects.new("Schrift", None); sc.collection.objects.link(bk); bk.location = (-.325, -.10, 0); bk.rotation_euler.z = math.radians(14)
b = doos("Blad", .142, .205, .011, papier, bk, .001); b.location.z = .007
for z in (.001, .0133): b = doos("Kaft", .148, .21, .002, linnen, bk, .0009); b.location.z = z
b = draai("Potlood", [(0, 0), (.0036, .009), (.0036, .165), (0, .166)], mat("Potlood", (.02, .10, .42), .4), (-.36, -.17, .0179), 6); b.rotation_euler = (math.radians(-90), 0, math.radians(-22))

# ---------- shots: (begin, eind, van, naar) in seconden ----------
def L(a, b, p): return tuple(x+(y-x)*p for x, y in zip(a, b))
Lm = (-.03, .155, .115)      # midden laptopscherm
SHOTS = [
 (0.0, 2.35, dict(p=(.05, -.80, .30), n=(-.01, .10, .165), mm=37, f=5.6, s=Lm), dict(p=(.0, -.62, .25), n=(-.028, .10, .152), mm=37, f=5.6, s=Lm)),
 (2.35, 3.2, dict(p=(.118, -.035, .112), n=(.094, .096, .010), mm=44, f=11, s=None), dict(p=(.112, -.012, .098), n=(.094, .094, .010), mm=44, f=11, s=None)),
 (3.2, 7.2, dict(p=(-.17, -.60, .23), n=(-.030, .10, .155), mm=37, f=5.6, s=Lm), dict(p=(-.02, -.55, .21), n=(-.030, .10, .148), mm=37, f=5.6, s=Lm)),
 (7.2, 10.6, dict(p=(.15, -.56, .24), n=(-.026, .10, .152), mm=37, f=5.6, s=Lm), dict(p=(.05, -.52, .21), n=(-.030, .10, .146), mm=37, f=5.6, s=Lm)),
 (10.6, 14.6, dict(p=(.12, -.62, .20), n=(.135, .02, .125), mm=40, f=11, s=(.212, -.13, .08)), dict(p=(.09, -.55, .18), n=(.130, .02, .118), mm=40, f=11, s=(.212, -.13, .08))),
 (14.6, 18.6, dict(p=(-.12, -.62, .24), n=(-.030, .10, .155), mm=37, f=5.6, s=Lm), dict(p=(-.03, -.52, .205), n=(-.030, .10, .146), mm=37, f=5.6, s=Lm)),
 (18.6, 21.4, dict(p=(.16, -.88, .34), n=(.055, .06, .16), mm=37, f=8, s=(.05, 0, .1)), dict(p=(.06, -.94, .35), n=(.045, .06, .165), mm=37, f=8, s=(.05, 0, .1))),
 (21.4, 25.1, dict(p=(.05, -.86, .32), n=(.03, .08, .165), mm=37, f=8, s=Lm), dict(p=(-.02, -.60, .24), n=(-.03, .10, .152), mm=37, f=8, s=Lm)),
]
r.resolution_x, r.resolution_y = [int(x) for x in arg("--res", ["1080", "1920"], 2)]
bl = arg("--beelden", "0-0"); lijst = [int(x) for x in bl.split(",")] if "," in bl or "-" not in bl else list(range(int(bl.split("-")[0]), int(bl.split("-")[1])+1, int(arg("--stap", 1))))
def beeld(node, pad):
    oud = node.image; node.image = D.images.load(pad); node.image.colorspace_settings.name = "sRGB"
    if oud: D.images.remove(oud)
def dichtst(m, f):
    k = sorted(int(x[:4]) for x in os.listdir(m) if x[:4].isdigit()); return f"{m}/{k[max(0, bisect.bisect_right(k, f)-1)]:04d}.png"
import time
for f in lijst:
    t = f/30; a, b, v, n = [s for s in SHOTS if s[0] <= t][-1]; q = (t-a)/(b-a); q = q*q*(3-2*q)*.5+q*.5
    for o in [TELDELEN[1], *tel.children_recursive]: o.hide_render = t < 7.2 or t >= 21.4   # telefoon komt pas in beeld als hij meedoet
    s = v["s"]
    if s is None: s = Vector(lap.location)+DEL.location
    kijk(L(v["p"], n["p"], q), L(v["n"], n["n"], q), v["mm"], v["f"], s)
    DEL.location.z = .0124 - .0011*max(0, 1-abs(t-2.85)/.12)
    beeld(IL, dichtst(arg("--laptop"), f)); beeld(IT, dichtst(arg("--telefoon"), f))
    r.filepath = f"{uit}/{f:04d}.jpg"; t0 = time.time(); bpy.ops.render.render(write_still=True); print("BEELD", f, round(time.time()-t0, 1), "s", flush=True)
