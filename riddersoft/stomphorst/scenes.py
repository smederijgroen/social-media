"""RidderSoft-reel 'eigen systeem': stills met toestellen in Blender (Cycles).
Gebruik: python3 scenes.py <uitvoermap> <schaal 0.25..1.15> <samples> [scene ...]
Schrijft <scene>.png en <scene>.json (hoeken van het scherm in beeldpunten van 1080x1920)."""
import bpy, sys, json, math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
OUT, SCALE, SAMPLES = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
NAMES = sys.argv[4:] or ["truck", "talen", "vakantie"]
BLAUW, GRAFIET, STAAL = (.028, .159, .767), (.008, .009, .012), (.68, .73, .79)

def mat(name, col, rough=.45, metal=0, coat=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal; b.inputs["Coat Weight"].default_value = coat
    return m
def zet(o, m, bevel=0, seg=5, smooth=True):
    o.data.materials.clear(); o.data.materials.append(m)
    if bevel:
        b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = seg; b.limit_method = "ANGLE"
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
        if bevel: o.modifiers.new("n", "WEIGHTED_NORMAL")
    return o
def box(size, loc, m, bevel=.01, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object
    o.scale = size; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if parent: o.parent = parent
    return zet(o, m, bevel)
def cyl(r, h, loc, m, bevel=.01, rot=(0, 0, 0), parent=None, r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=96, radius1=r, radius2=r if r2 is None else r2, depth=h, location=loc, rotation=rot); o = bpy.context.object
    if parent: o.parent = parent
    return zet(o, m, bevel, 4)
def vorm(polys, depth, loc, m, bevel=.03, rot=(math.pi / 2, 0, 0), parent=None, scale=1):
    """Vlakke vorm (punten in x,z) met dikte; meer lijnen in polys zijn gaten."""
    c = bpy.data.curves.new("v", "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = depth / 2; c.bevel_depth = bevel; c.bevel_resolution = 5
    for pts in polys:
        s = c.splines.new("POLY"); s.points.add(len(pts) - 1); s.use_cyclic_u = True
        for p, q in zip(s.points, pts): p.co = (q[0] * scale, q[1] * scale, 0, 1)
    o = bpy.data.objects.new("v", c); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    c.materials.append(m)
    if parent: o.parent = parent
    return o
def rond(w, h, r, n=14, cx=0, cy=0):
    p = []
    for (x, y, a) in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        p += [(cx + x + r*math.cos(math.radians(a+90*i/n)), cy + y + r*math.sin(math.radians(a+90*i/n))) for i in range(n+1)]
    return p
def cirkel(r, cx=0, cy=0, n=48): return [(cx + r*math.cos(2*math.pi*i/n), cy + r*math.sin(2*math.pi*i/n)) for i in range(n)]
def leeg(loc, rot):
    e = bpy.data.objects.new("e", None); bpy.context.collection.objects.link(e); e.location = loc; e.rotation_euler = [math.radians(a) for a in rot]; return e
def lijn(pts, m, r=.012):
    c = bpy.data.curves.new("l", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 6; c.resolution_u = 24
    s = c.splines.new("BEZIER"); s.bezier_points.add(len(pts) - 1)
    for b, p in zip(s.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = "AUTO"
    o = bpy.data.objects.new("l", c); bpy.context.collection.objects.link(o); c.materials.append(m); return o

def toestel(M, w, h, loc, rot, r=.09, rand=.028, d=.07):
    """Telefoon of tablet; geeft de vier hoeken van het scherm (linksboven, rechtsboven, rechtsonder, linksonder)."""
    e = leeg(loc, rot)
    vorm([rond(w, h, r)], d - .02, (0, 0, 0), M["graf"], .01, parent=e)
    vorm([rond(w - .012, h - .012, r - .006)], .004, (0, -d/2 - .001, 0), M["glas"], .001, parent=e)
    sw, sh = w - 2*rand, h - 2*rand
    return [e, [(-sw/2, -d/2 - .005, sh/2), (sw/2, -d/2 - .005, sh/2), (sw/2, -d/2 - .005, -sh/2), (-sw/2, -d/2 - .005, -sh/2)], sw / sh]

def bouw(naam):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    M = dict(graf=mat("graf", GRAFIET, .32, .6), glas=mat("glas", (.004, .005, .007), .12, 0, .3), blauw=mat("blauw", BLAUW, .3, 0, .5),
             wit=mat("wit", (.86, .88, .9), .42), staal=mat("staal", STAAL, .28, .9), grijs=mat("grijs", (.42, .47, .54), .45), oranje=mat("oranje", (.85, .24, .045), .4))
    # vloer en wand uit één stuk
    vl = mat("vloer", (.80, .835, .87), .55)
    v, f, n = [], [], 24
    prof = [(-8, 0), (1.6, 0)] + [(1.6 + 1.4*math.sin(a), 1.4 - 1.4*math.cos(a)) for a in [math.pi/2*i/n for i in range(1, n+1)]] + [(3.0, 9)]
    for y, z in prof: v += [(-9, y, z), (9, y, z)]
    for i in range(len(prof)-1): f.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    me = bpy.data.meshes.new("vl"); me.from_pydata(v, [], f); o = bpy.data.objects.new("vl", me); bpy.context.collection.objects.link(o); zet(o, vl)
    zoom, midden = 1.35, .8
    if naam == "laptop":
        zoom, midden = 2.62, .74
        box((2.3, 1.5, .07), (0, -.15, .05), M["staal"], .03)
        box((1.95, .72, .012), (0, .06, .088), M["graf"], .02)
        for r in range(5):
            for k in range(13): box((.128, .115, .014), (-.87 + k*.145, .33 - r*.135, .1), M["glas"], .012)
        box((.7, .42, .006), (0, -.61, .087), M["grijs"], .02)
        e, hoek, ar = toestel(M, 2.3, 1.48, (0, .72, .82), (-13, 0, 0), .06, .04, .045)
        cyl(.17, .36, (1.17, 1.25, .18), M["blauw"], .03); lijn([(1.32, 1.22, .27), (1.45, 1.2, .2), (1.32, 1.22, .1)], M["blauw"], .025)
        lijn([(-3, -.2, .015), (-1.5, .5, .015), (-1.1, .3, .03)], M["blauw"], .014)
    elif naam == "kassa":
        zoom, midden = 1.62, .92
        e, hoek, ar = toestel(M, 1.24, 1.66, (0, 0, .98), (-9, 0, 5), .07, .035, .06)
        box((.34, .42, .03), (.03, .28, .02), M["staal"], .014); box((.16, .05, .8), (.03, .3, .42), M["staal"], .02, rot=(math.radians(-9), 0, 0))
        t = leeg((.5, -.62, .06), (-62, 0, -14))
        box((.27, .07, .46), (0, 0, 0), M["graf"], .035, t); box((.21, .01, .15), (0, -.036, .12), M["glas"], .008, t)
        for r in range(4):
            for k in range(3): box((.05, .014, .032), (-.068 + k*.068, -.038, -.01 - r*.05), [M["wit"], M["wit"], M["wit"], [M["oranje"], M["wit"], M["blauw"]][k]][r], .008, t)
        for x, y, h, m in ((-.72, .5, .5, "wit"), (.78, .62, .62, "blauw")):
            cyl(.12, h, (x, y, h/2), M[m], .03); cyl(.045, .09, (x, y, h + .04), M["graf"], .01)
    elif naam == "talen":
        zoom, midden = 1.86, .82
        hoek = []
        for x, y, yw, dz in ((-.60, .28, 9, 0), (.60, .28, -9, 0), (0, -.12, 0, 0)):
            e, h4, ar = toestel(M, .62, 1.27, (x, y, .645), (-7, 0, yw), .085, .022)
            hoek += [e.matrix_basis @ Vector(p) if 0 else (e, p) for p in h4]
            box((.24, .24, .03), (x, y + .17, .016), M["staal"], .014); box((.1, .03, .56), (x, y + .13, .29), M["staal"], .014, rot=(math.radians(-7), 0, math.radians(yw)))
    elif naam == "vakantie":
        zoom, midden = 2.2, .82
        # dichte laptop met koffer erachter
        box((1.5, 1.0, .05), (-.12, -.45, .045), M["staal"], .024); box((1.48, .98, .03), (-.12, -.45, .09), M["grijs"], .014)
        box((.3, .3, .3), (0, 9, 9), M["staal"], .01)
        k = leeg((.3, .62, .1), (0, 0, -12))
        box((1.0, .46, 1.36), (0, 0, .72), M["blauw"], .13, k)
        for i in range(5): box((.05, .47, 1.12), (-.32 + i*.16, 0, .72), M["blauw"], .02, k).location.y = -.012
        for x in (-.38, .38):
            for y in (-.13, .13): cyl(.065, .05, (x, y, -.03), M["graf"], .012, (0, math.pi/2, 0), k)
        for x in (-.2, .2): cyl(.017, .55, (x, .06, 1.62), M["staal"], .004, parent=k)
        box((.46, .06, .06), (0, .06, 1.9), M["graf"], .026, k)
        # bagagelabel en mok
        box((.17, .012, .26), (.30, -.262, 1.02), M["oranje"], .02, k, (0, .18, 0))
        cyl(.13, .27, (-.62, -.3, .25), M["wit"], .025); lijn([(-.74, -.32, .33), (-.85, -.33, .26), (-.74, -.32, .17)], M["wit"], .02)
        e, hoek, ar = leeg((0, 0, 0), (0, 0, 0)), [], 1
    else:
        yaw = {"truck": -7, "socials": -6, "auto": 6, "salon": -6, "portaal": 5}[naam]
        e, hoek, ar = toestel(M, .76, 1.56, (0, 0, .79), (-7, 0, yaw), .105, .026)
        box((.3, .3, .03), (0, .2, .016), M["staal"], .014); box((.12, .03, .7), (0, .16, .36), M["staal"], .014, rot=(math.radians(-7), 0, math.radians(yaw)))
        if naam == "socials":
            hart = [(.016*16*math.sin(a)**3, .016*(13*math.cos(a) - 5*math.cos(2*a) - 2*math.cos(3*a) - math.cos(4*a))) for a in [2*math.pi*i/80 for i in range(80) if 2 < i < 78 and abs(i-40) > 2]]
            vorm([hart], .1, (-.55, .55, .36), M["oranje"], .035, (math.radians(84), 0, math.radians(14)))
            vorm([rond(.5, .5, .13), [(-.07, -.1), (-.07, .1), (.11, 0)]], .1, (.57, .5, .31), M["blauw"], .02, (math.radians(84), 0, math.radians(-14)))
            b = rond(.46, .32, .12); vorm([b], .08, (.56, .75, .93), M["wit"], .02, (math.radians(90), 0, math.radians(-10)))
            box((.03, .03, 1.0), (.56, .82, .4), M["staal"], .01)
        if naam == "truck":
            with bpy.data.libraries.load("/tmp/truck.blend") as (a_, b_): b_.objects = ["truck"]
            tr = b_.objects[0]; bpy.context.collection.objects.link(tr)
            tr.scale = (.185,)*3; tr.rotation_euler = (0, 0, math.radians(199)); tr.location = (1.02, 1.0, .005)
        if naam == "auto":
            c = leeg((.08, .75, .0), (0, 0, 12))
            zij = [(-.98,.2),(-1,.34),(-.95,.47),(-.62,.54),(-.36,.79),(-.22,.84),(.28,.84),(.42,.79),(.7,.54),(.93,.5),(1.0,.4),(1.0,.2)]
            vorm([zij], .62, (0, 0, 0), M["blauw"], .05, parent=c)
            for s in (-1, 1): vorm([[(-.47,.55),(-.28,.76),(-.02,.77),(-.02,.55)]], .01, (0, s*.362, 0), M["glas"], .006, parent=c); vorm([[(.05,.55),(.05,.77),(.3,.76),(.5,.55)]], .01, (0, s*.362, 0), M["glas"], .006, parent=c)
            for x in (-.6, .6):
                for y in (-.34, .34): cyl(.2, .13, (x, y, .2), M["graf"], .03, (math.pi/2, 0, 0), c); cyl(.11, .15, (x, y, .2), M["staal"], .01, (math.pi/2, 0, 0), c)
            for y in (-.2, .2): box((.03, .13, .06), (-1.035, y, .41), M["wit"], .015, c); box((.03, .13, .06), (1.04, y, .41), M["oranje"], .015, c)
        if naam == "salon":
            # kappersbord met strepen
            p = mat("strepen", (1, 1, 1), .25, 0, .4); nt = p.node_tree; N = nt.nodes; L = nt.links
            tc = N.new("ShaderNodeTexCoord"); sx = N.new("ShaderNodeSeparateXYZ"); at = N.new("ShaderNodeMath"); at.operation = "ARCTAN2"
            L.new(tc.outputs["Object"], sx.inputs[0]); L.new(sx.outputs["Y"], at.inputs[0]); L.new(sx.outputs["X"], at.inputs[1])
            d1 = N.new("ShaderNodeMath"); d1.operation = "MULTIPLY"; d1.inputs[1].default_value = 1/(2*math.pi); L.new(at.outputs[0], d1.inputs[0])
            d2 = N.new("ShaderNodeMath"); d2.operation = "MULTIPLY_ADD"; d2.inputs[1].default_value = 1.9; L.new(sx.outputs["Z"], d2.inputs[0]); L.new(d1.outputs[0], d2.inputs[2])
            fr = N.new("ShaderNodeMath"); fr.operation = "FRACT"; L.new(d2.outputs[0], fr.inputs[0])
            cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.interpolation = "CONSTANT"; el = cr.color_ramp.elements
            el[0].color = (.88, .9, .92, 1); el[1].position = .25; el[1].color = (*BLAUW, 1)
            a = el.new(.5); a.color = (.88, .9, .92, 1); a = el.new(.75); a.color = (.72, .05, .04, 1)
            L.new(fr.outputs[0], cr.inputs[0]); L.new(cr.outputs[0], N["Principled BSDF"].inputs["Base Color"])
            cyl(.13, .85, (-.55, .5, .56), p, 0); 
            for z, h in ((.07, .14), (1.03, .1)): cyl(.165, h, (-.55, .5, z), M["staal"], .025)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.12, location=(-.55, .5, 1.12), segments=48, ring_count=24); zet(bpy.context.object, M["staal"])
            for x, y, r, h, m in ((.5, .42, .12, .5, "wit"), (.7, .75, .13, .74, "blauw")):
                cyl(r, h, (x, y, h/2), M[m], .035); cyl(.045, .08, (x, y, h + .03), M["graf"], .01); box((.15, .05, .035), (x - .04, y, h + .09), M["graf"], .012)
            k = [(-.34, 0), (.34, 0), (.34, .14)] + sum([[(.34 - i*.034 - .017, .14), (.34 - i*.034 - .017, .05), (.34 - i*.034 - .034, .05), (.34 - i*.034 - .034, .14)] for i in range(19)], []) + [(-.34, .14)]
            vorm([k], .012, (.1, -.45, .015), M["graf"], .004, (0, 0, math.radians(8)))
        if naam == "portaal":
            def ballon(w, h, s): 
                r = rond(w, h, h*.38); i = 3*15  # punt onderaan
                return r[:i] + [(-s*w*.12, -h/2), (-s*w*.3, -h/2 - .13), (-s*w*.32, -h/2)][::1] + r[i:] if s < 0 else r[:i] + [(w*-.3, -h/2), (w*-.32, -h/2 - .13), (w*-.1, -h/2)] + r[i:]
            o = [cirkel(.045, x, 0) for x in (-.15, 0, .15)]
            vorm([rond(.62, .4, .15)] + o, .1, (-.52, .6, .62), M["blauw"], .025, (math.radians(88), 0, math.radians(12)))
            vorm([[(-.1, 0), (.1, 0), (-.06, -.16)]], .1, (-.62, .58, .42), M["blauw"], .02, (math.radians(88), 0, math.radians(12)))
            box((.03, .03, .5), (-.5, .64, .24), M["staal"], .01)
            # moersleutel
            hx = [(.075*math.cos(math.radians(60*i+30)), .52 + .075*math.sin(math.radians(60*i+30))) for i in range(6)]
            omtrek = [(-.055, -.4), (.055, -.4), (.055, .38)] + [(.15*math.cos(a), .52 + .15*math.sin(a)) for a in [math.radians(-65 + 310*i/40) for i in range(41)]] + [(-.055, .38)]
            vorm([omtrek, hx], .05, (.55, .5, .44), M["staal"], .015, (math.radians(82), math.radians(0), math.radians(-12)))
        lijn([(-3, .1, .015), (-1.0, -.35, .015), (-.25, .12, .015), (0, .2, .02)], M["blauw"], .012)
    # licht
    def licht(loc, doel, e, maat, kleur=(1, 1, 1)):
        l = bpy.data.lights.new("a", "AREA"); l.energy = e; l.size = maat; l.color = kleur
        o = bpy.data.objects.new("a", l); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(doel) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    licht((-3.2, -2.6, 4.6), (0, .2, .5), 230, 2.2, (1, .97, .93)); licht((3.6, -2.2, 2.6), (0, .3, .6), 60, 3, (.86, .92, 1)); licht((0, 1.2, 5.5), (0, 1.0, 0), 90, 3)
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.82, .87, .93, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .55
    # camera: beeldbreedte 'zoom' ter hoogte van het toestel
    cam = bpy.data.cameras.new("c"); cam.sensor_fit = "HORIZONTAL"; cam.sensor_width = 24; cam.lens = 62
    c = bpy.data.objects.new("c", cam); bpy.context.collection.objects.link(c); S.camera = c
    d = zoom * 62 / 24; c.location = (0, -d, midden + d*.13); c.rotation_euler = (math.radians(90 - 7.4), 0, 0)
    cam.shift_y = {"laptop": .02}.get(naam, .155)
    cam.dof.use_dof = True; cam.dof.focus_distance = d; cam.dof.aperture_fstop = .9 if naam != "laptop" else 1.2
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = SAMPLES; S.cycles.use_denoising = True; S.cycles.max_bounces = 6
    S.render.resolution_x, S.render.resolution_y = 1080, 1920; S.render.resolution_percentage = round(SCALE*100)
    S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .55
    S.render.image_settings.file_format = "PNG"; S.render.filepath = f"{OUT}/{naam}.png"
    bpy.context.view_layer.update()
    px = []
    for p in hoek:
        o_, p = p if naam == "talen" else (e, p)
        q = world_to_camera_view(S, c, o_.matrix_world @ Vector(p)); px.append([round(q.x*1080, 2), round((1-q.y)*1920, 2)])
    json.dump({"hoeken": px, "verhouding": ar}, open(f"{OUT}/{naam}.json", "w")); print(naam, px, round(ar, 4))
    bpy.ops.render.render(write_still=True)
for n in NAMES: bouw(n)
