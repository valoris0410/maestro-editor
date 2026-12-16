# Escena 3D: el celular boca abajo junto al plato (meses malos). Blender headless:
# blender -b -P escena_celular.py -- <salida> [still|anim]
import bpy, sys, math
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "//render_"
MODE = argv[1] if len(argv) > 1 else "still"

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = 30
sc.frame_start, sc.frame_end = 1, 90
ee = sc.eevee
for k, v in (("use_raytracing", True), ("taa_render_samples", 64), ("use_shadows", True)):
    try: setattr(ee, k, v)
    except Exception: pass
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"

def mat(name, base, rough=.5, metal=0., emis=None, es=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emis:
        b.inputs["Emission Color"].default_value = (*emis, 1); b.inputs["Emission Strength"].default_value = es
    return m

def box(name, loc, size, m, bevel=0.):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name
    o.scale = (size[0]/2, size[1]/2, size[2]/2); bpy.ops.object.transform_apply(scale=True)
    if bevel:
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = bevel; bv.segments = 6
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

# mesa de madera (textura procedural)
wood = bpy.data.materials.new("madera"); wood.use_nodes = True
nt = wood.node_tree; bsdf = nt.nodes["Principled BSDF"]
wave = nt.nodes.new("ShaderNodeTexWave"); wave.inputs["Scale"].default_value = 3.0; wave.inputs["Distortion"].default_value = 6
wave.bands_direction = "Y"
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].color = (0.10, 0.065, 0.04, 1); ramp.color_ramp.elements[1].color = (0.28, 0.17, 0.09, 1)
nt.links.new(wave.outputs["Fac"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.42
box("mesa", (0, 0, -0.02), (3.0, 2.0, 0.04), wood)

# plato
pl = mat("porcelana", (0.92, 0.90, 0.86), .18)
bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=0.012, location=(-0.22, 0.02, 0.006), vertices=96)
p = bpy.context.object; p.data.materials.append(pl); bv = p.modifiers.new("b", "BEVEL"); bv.width = .004; bv.segments = 4; bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_torus_add(major_radius=0.135, minor_radius=0.008, location=(-0.22, 0.02, 0.014)); bpy.context.object.data.materials.append(pl); bpy.ops.object.shade_smooth()
# comida apenas tocada
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(-0.24, 0.03, 0.018)); f = bpy.context.object; f.scale = (1.3, 1, .35)
f.data.materials.append(mat("comida", (0.55, 0.42, 0.25), .6)); bpy.ops.object.shade_smooth()
# tenedor
box("tenedor", (-0.42, 0.02, 0.004), (0.012, 0.19, 0.004), mat("acero", (0.8, 0.8, 0.82), .22, 1.0), .002)

# celular boca abajo
body = mat("celular", (0.02, 0.02, 0.025), .35, .2)
ph = box("celular", (0.17, -0.02, 0.0045), (0.075, 0.158, 0.009), body, .006)
ph.rotation_euler[2] = math.radians(-14)
cam_m = mat("lente", (0.01, 0.01, 0.01), .05, .8)
for dx, dy in ((-0.018, 0.055), (0.0, 0.055), (-0.018, 0.035)):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.0065, depth=0.003, location=(0.17 + dx, -0.02 + dy, 0.0098), vertices=48)
    c = bpy.context.object; c.data.materials.append(cam_m); c.parent = ph; c.matrix_parent_inverse = ph.matrix_world.inverted()
# vaso de agua
glass = mat("vidrio", (0.9, 0.95, 1.0), .02); glass.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 1.0
bpy.ops.mesh.primitive_cylinder_add(radius=0.035, depth=0.11, location=(-0.02, 0.22, 0.055), vertices=64); bpy.context.object.data.materials.append(glass); bpy.ops.object.shade_smooth()

# luz fría de cocina + rebote
bpy.ops.object.light_add(type="AREA", location=(0.3, 0.6, 1.4)); L = bpy.context.object; L.data.energy = 120; L.data.size = 0.6
L.data.color = (0.70, 0.80, 1.0); L.rotation_euler = (math.radians(-25), math.radians(10), 0)
bpy.ops.object.light_add(type="SPOT", location=(-0.6, -0.8, 0.9)); S = bpy.context.object; S.data.energy = 25; S.data.color = (0.6, 0.7, 0.95); S.data.spot_size = math.radians(60)
S.rotation_euler = (math.radians(55), 0, math.radians(-35))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.01, 0.012, 0.018, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.6

# cámara con push-in y profundidad de campo
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 50; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 1.8
bpy.ops.object.empty_add(location=(0.17, -0.02, 0.005)); tgt = bpy.context.object; cam.data.dof.focus_object = tgt
tc = cam.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
cam.location = (0.55, -0.75, 0.42); cam.keyframe_insert("location", frame=1)
cam.location = (0.32, -0.38, 0.22); cam.keyframe_insert("location", frame=90)
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = "BEZIER"; kp.easing = "EASE_IN_OUT"

sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
if MODE == "still":
    sc.frame_set(60); bpy.ops.render.render(write_still=True)
else:
    sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
    bpy.ops.render.render(animation=True)
