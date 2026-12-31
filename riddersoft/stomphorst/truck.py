import sys,os
p='/home/user/stomphorst-website/3d/film.py'
src=open(p).read().split("# --- groepen aan lege objecten")[0]
sys.argv=['x','--','--uit','/tmp']; __file__=p
exec(compile(src,p,'exec'))
W0.hide_render=True
bpy.data.objects.remove(W0)
bpy.ops.object.select_all(action="DESELECT")
import mathutils
dg=bpy.context.evaluated_depsgraph_get(); objs=[o for o in bpy.data.objects if o.type in('MESH','CURVE','FONT')]
for o in objs: o.select_set(True)
bpy.context.view_layer.objects.active=objs[0]
bpy.ops.object.duplicates_make_real() if False else None
bpy.ops.object.make_single_user(object=True,obdata=True)
bpy.ops.object.convert(target='MESH')
bpy.ops.object.join(); o=bpy.context.object; o.name='truck'; bpy.ops.object.transform_apply()
print(len(o.data.polygons), o.dimensions, [tuple(round(c,2) for c in b) for b in o.bound_box][:7:6])
bpy.data.libraries.write('/tmp/truck.blend',{o},fake_user=True)
