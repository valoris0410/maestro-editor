# lib3d — utilidades para armar escenas de reels en Blender por script (Maestro Editor, 02-12-2026)
import bpy, math, os
from mathutils import Vector

def nueva_escena(w=1080, h=1920, fps=30, muestras=16, pct=100, ray=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE_NEXT"
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, pct
    sc.render.fps = fps
    ee = sc.eevee
    for k, v in (("use_raytracing", ray), ("taa_render_samples", muestras), ("use_shadows", True), ("use_volumetric_shadows", False)):
        try: setattr(ee, k, v)
        except Exception: pass
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.render.film_transparent = False
    return sc

def mundo(col=(0.01, 0.012, 0.018), fuerza=0.5):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = fuerza

def mat(nombre, base, rough=.5, metal=0., emis=None, es=0., trans=0., img=None):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if trans: b.inputs["Transmission Weight"].default_value = trans
    if img:
        tx = m.node_tree.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(img)
        m.node_tree.links.new(tx.outputs["Color"], b.inputs["Base Color"])
        if emis is not None:
            m.node_tree.links.new(tx.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = es
    elif emis:
        b.inputs["Emission Color"].default_value = (*emis, 1); b.inputs["Emission Strength"].default_value = es
    return m

def madera(c1=(0.10, 0.065, 0.04), c2=(0.30, 0.18, 0.09), escala=1.2):
    m = bpy.data.materials.new("madera"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = escala; wv.inputs["Distortion"].default_value = 3; wv.inputs["Detail"].default_value = 4; wv.bands_direction = "Y"
    r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].color = (*c2, 1)
    nt.links.new(wv.outputs["Fac"], r.inputs["Fac"]); nt.links.new(r.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .45
    return m

def _fin(o, m, suave=True, bisel=0., seg=4):
    if bisel:
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = bisel; bv.segments = seg
    if m: o.data.materials.append(m)
    if suave: bpy.ops.object.shade_smooth()
    return o

def caja(loc, tam, m, bisel=0., rot=(0, 0, 0), nombre="caja"):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.name = nombre
    o.scale = (tam[0]/2, tam[1]/2, tam[2]/2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); return _fin(o, m, True, bisel)

def cil(loc, r, alto, m, rot=(0, 0, 0), v=64, bisel=0.):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=alto, location=loc, rotation=rot, vertices=v); return _fin(bpy.context.object, m, True, bisel)

def esfera(loc, r, m, esc=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24); o = bpy.context.object; o.scale = esc; return _fin(o, m)

def plano(loc, tam, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot); o = bpy.context.object; o.scale = (tam[0]/2, tam[1]/2, 1); return _fin(o, m, False)

def luz_area(loc, rot, energia, color, tam=0.5):
    bpy.ops.object.light_add(type="AREA", location=loc, rotation=rot); L = bpy.context.object; L.data.energy = energia; L.data.color = color; L.data.size = tam; return L

def luz_punto(loc, energia, color, radio=0.05):
    bpy.ops.object.light_add(type="POINT", location=loc); L = bpy.context.object; L.data.energy = energia; L.data.color = color; L.data.shadow_soft_size = radio; return L

def persona(loc, rot_z=0, alto=1.65, m=None, sentada=False, nena=False):
    """Silueta humana estilizada de bloques suaves (se ve en contraluz / desenfocada)."""
    m = m or mat("piel_sombra", (0.05, 0.045, 0.04), .7)
    s = 0.72 if nena else 1.0; z0 = loc[2]
    partes = []
    torso_h = 0.55*s; cadera = z0 + (0.45 if sentada else 0.9)*s
    partes.append(esfera((loc[0], loc[1], cadera + torso_h/2), 0.19*s, m, (1.0, 0.62, torso_h/0.38)))
    partes.append(esfera((loc[0], loc[1], cadera + torso_h + 0.07*s), 0.055*s, m, (1, 1, 1.3)))  # cuello
    partes.append(esfera((loc[0], loc[1], cadera + torso_h + 0.2*s), 0.105*s, m, (0.9, 1.0, 1.15)))  # cabeza
    partes.append(esfera((loc[0] - 0.02*s, loc[1] - 0.06*s, cadera + torso_h + 0.27*s), 0.07*s, m))  # pelo/rodete
    for sx in (-1, 1):
        partes.append(esfera((loc[0] + sx*0.22*s, loc[1], cadera + torso_h*0.55), 0.055*s, m, (1, 1, 4.2)))  # brazos
        if sentada:
            partes.append(esfera((loc[0] + sx*0.09*s, loc[1] + 0.22*s, cadera), 0.075*s, m, (1, 3.2, 1)))
            partes.append(esfera((loc[0] + sx*0.09*s, loc[1] + 0.45*s, cadera - 0.22*s), 0.065*s, m, (1, 1, 3.4)))
        else:
            partes.append(esfera((loc[0] + sx*0.09*s, loc[1], z0 + 0.45*s), 0.075*s, m, (1, 1, 6.0)))
    bpy.ops.object.empty_add(location=loc); raiz = bpy.context.object; raiz.name = "persona"
    for p in partes: p.parent = raiz; p.matrix_parent_inverse = raiz.matrix_world.inverted()
    raiz.rotation_euler[2] = rot_z
    return raiz

def persona_org(loc, rot_z=0, m=None, sentada=False, nena=False, pelo_largo=False, cabeza_baja=0.0):
    """Persona orgánica con metaballs (las formas se funden: hombros, cuello y cabeza continuos). Usar a contraluz/desenfocada."""
    m = m or mat("silueta", (0.035, 0.03, 0.028), .75)
    s = 0.74 if nena else 1.0
    bpy.ops.object.metaball_add(type="BALL", location=loc); mb = bpy.context.object; mb.name = "persona"
    d = mb.data; d.resolution = 0.025; d.render_resolution = 0.012; d.threshold = 0.35
    for e in list(d.elements): d.elements.remove(e)
    cad = (0.46 if sentada else 0.92)*s
    def el(x, y, z, r, tipo="BALL", sz=(1, 1, 1)):
        e = d.elements.new(); e.type = tipo; e.co = (x*s, y*s, z); e.radius = r*s*1.7
        if tipo == "ELLIPSOID": e.size_x, e.size_y, e.size_z = sz
        e.stiffness = 1.0
    el(0, 0, cad + 0.05, 0.2, "ELLIPSOID", (1.0, 0.75, 0.9))         # cadera
    el(0, 0, cad + 0.3*s, 0.22, "ELLIPSOID", (1.0, 0.68, 1.2))        # torso
    el(-0.17, 0, cad + 0.5*s, 0.11); el(0.17, 0, cad + 0.5*s, 0.11)  # hombros
    el(0, 0, cad + 0.62*s, 0.07)                                      # cuello
    hz = cad + 0.78*s
    el(0, 0.03*cabeza_baja, hz - 0.03*cabeza_baja, 0.13, "ELLIPSOID", (0.85, 0.95, 1.1))  # cabeza
    el(-0.02, -0.07, hz + 0.08, 0.075 if not pelo_largo else 0.1)  # rodete / pelo
    if pelo_largo: el(0, -0.08, hz - 0.12, 0.1, "ELLIPSOID", (1, 0.6, 1.6))
    for sx in (-1, 1):
        el(sx*0.22, 0.02, cad + 0.32*s, 0.07, "ELLIPSOID", (1, 1, 2.6))   # brazos
        if sentada:
            el(sx*0.1, 0.22, cad + 0.02, 0.09, "ELLIPSOID", (1, 2.4, 1)); el(sx*0.1, 0.42, cad - 0.22*s, 0.075, "ELLIPSOID", (1, 1, 2.6))
        else:
            el(sx*0.1, 0, cad - 0.42*s, 0.085, "ELLIPSOID", (1, 1, 4.4))
    mb.data.materials.append(m); mb.rotation_euler[2] = rot_z
    return mb

def camara(pos0, pos1, objetivo, lente=35, f=2.0, frames=90, foco=None, rueda=0.0):
    bpy.ops.object.camera_add(); cam = bpy.context.object; sc = bpy.context.scene; sc.camera = cam
    cam.data.lens = lente; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = f
    bpy.ops.object.empty_add(location=objetivo); t = bpy.context.object; cam.data.dof.focus_object = foco or t
    tc = cam.constraints.new("TRACK_TO"); tc.target = t; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
    cam.location = pos0; cam.keyframe_insert("location", frame=1)
    cam.location = pos1; cam.keyframe_insert("location", frame=frames)
    if rueda:
        cam.rotation_euler[2] = 0
    for fc in cam.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "BEZIER"; kp.easing = "EASE_IN_OUT"
    sc.frame_start, sc.frame_end = 1, frames
    return cam, t

def render(salida, modo="still", cuadro=None):
    sc = bpy.context.scene
    if modo == "still":
        sc.frame_set(cuadro or (sc.frame_end*2)//3); sc.render.image_settings.file_format = "PNG"; sc.render.filepath = salida
        bpy.ops.render.render(write_still=True)
    else:
        sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92; sc.render.filepath = salida
        bpy.ops.render.render(animation=True)

# ---------- personas realistas con MPFB (MakeHuman, CC0) ----------
def humano(loc=(0, 0, 0), rot_z=0.0, genero=0.0, edad=0.5, peso=0.5, altura=0.5, piel="middleage_caucasian_female",
           pelo="ponytail01", ropa=("female_casualsuit01", "shoes01"), cejas="eyebrow001", pestanas="eyelashes01", rig=True):
    """edad: 0=1 año, 0.1875=11 años, 0.5=25, ~0.7=40. genero 0=mujer. Devuelve (basemesh, armature o None)."""
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
    from bl_ext.user_default.mpfb.services.assetservice import AssetService as A
    from bl_ext.user_default.mpfb.services.targetservice import TargetService as T
    macro = T.get_default_macro_info_dict()
    macro.update({"gender": genero, "age": edad, "weight": peso, "height": altura, "race": {"asian": .1, "caucasian": .8, "african": .1}})
    bm = H.create_human(macro_detail_dict=macro, feet_on_ground=True, scale=0.1)
    def f(tipo, nombre, mat=False):
        for p in (A.list_mhmat_assets(tipo) if mat else A.list_mhclo_assets(tipo)):
            if p.stem == nombre: return str(p)
    arm = None
    if rig:
        try: arm = H.add_builtin_rig(bm, "default")
        except Exception as e: print("rig:", e)
    try: H.set_character_skin(f("skins", piel, True), bm, skin_type="MAKESKIN")
    except Exception as e: print("piel:", e)
    for tipo, nom in (("eyes", "high-poly"), ("eyebrows", cejas), ("eyelashes", pestanas), ("hair", pelo)) + tuple(("clothes", c) for c in ropa):
        if not nom: continue
        try: H.add_mhclo_asset(f(tipo, nom), bm, asset_type={"eyes": "Eyes", "eyebrows": "Eyebrows", "eyelashes": "Eyelashes", "hair": "Hair", "clothes": "Clothes"}[tipo], subdiv_levels=0, set_up_rigging=bool(arm))
        except Exception as e: print(tipo, nom, e)
    raiz = arm or bm
    raiz.location = loc; raiz.rotation_euler[2] = rot_z
    return bm, arm

def pose(arm, huesos):
    """huesos: {nombre: (rx, ry, rz) en grados} sobre el rig 'default' de MPFB (p.ej. 'upperarm01.L', 'lowerarm01.L', 'neck01', 'head', 'spine03')."""
    if not arm: return
    for n, r in huesos.items():
        b = arm.pose.bones.get(n)
        if b: b.rotation_mode = "XYZ"; b.rotation_euler = tuple(math.radians(v) for v in r)
