"""Run with Python + lupa, then Blender. Append -- ground, -- guomao or -- bajiao to both."""
from pathlib import Path
from math import radians
import json
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_elevated import ROOT, Mesh
from build_third_rail import box, PALETTE

BUILD = ROOT.parent / "build"
BUILD.mkdir(exist_ok=True)
CONFIG = {"ground": (0,7.5,"四 惠    Sihui"), "elevated": (8,2.5,"双 桥    Shuangqiao"),
          "portal": (0,2.5,""),
          "guomao": (-20,7.5,"国 贸    Guomao"), "bajiao": (-20,2.5,"八角游乐园   Bajiao Amusement Park")}
NAME = sys.argv[-1] if sys.argv[-1] in CONFIG else "elevated"
DATUM, TRACK_Y, SAMPLE = CONFIG[NAME]
UNDER = DATUM < 0
TUNNEL = UNDER and "tunnel" in sys.argv
ISLAND = TRACK_Y == 7.5
ENTRY_X, LIP = (28,28.5) if ISLAND else (0,31.1)
MANIFEST = BUILD / (NAME + "_scene.json")


def manifest():
    # Read the shipping Lua models and retain the original vertex and UV indices.
    from lupa.lua54 import LuaRuntime
    lua = LuaRuntime()
    lua.globals().package.path = (ROOT / "scripts/?.lua").as_posix()
    def load(path):
        lua.execute((ROOT / "models" / path).read_bytes())
        return lua.globals().data()
    items = []
    def collect(node, parent):
        t = list(node.transf.values())
        if node.mesh and not (node.name.startswith("back") or node.name.endswith("BackwardParts")):
            desc = load("mesh/" + node.mesh)
            attrs = desc.vertexAttr
            items.append(dict(mesh=node.mesh, transforms=parent+[t],
                              materials=list(node.materials.values()),
                              attrs=[dict(attrs.position), dict(attrs.uv0)],
                              slots=[[dict(m.indices.position), dict(m.indices.uv0)]
                                     for m in desc.subMeshes.values()]))
        if node.children:
            for child in node.children.values():
                collect(child, parent+[t])
    if NAME == "portal":
        for kind in ("single","double"):
            collect(load(f"model/railroad/bj_dkz4/portal/{kind}.mdl").lods[1].node,[])
        rail = load("model/railroad/bj_dkz4/16m.mdl").lods[1].node.children[2]
        for s in (-1,0,1):
            d = s or 1
            for x in (-8,8,24):
                collect(rail, [[d,0,0,0,0,d,0,0,0,0,1,0,x,s*TRACK_Y,0,1]])
        MANIFEST.write_text(json.dumps([items,[],len(items)]))
        return
    model_name = NAME+"_20" if UNDER else NAME
    station = load(f"model/station/rail/bj_dkz4/{model_name}.mdl")
    collect(station.lods[1].node, [])
    labels = [list(l.transf.values()) + list(l.size.values())
              for l in station.metadata.labelList.labels.values()]
    for s in (-1, 1):
        rail = load("model/railroad/bj_dkz4/16m.mdl").lods[1].node.children[2]
        direction = s if ISLAND else -s
        for x in range(-52, 53, 16) if UNDER else range(-56, 57, 16):
            collect(rail, [[direction,0,0,0,0,direction,0,0,0,0,1,0,x,s*TRACK_Y,DATUM,1]])
        if UNDER:
            tail = load("model/railroad/bj_dkz4/8m.mdl").lods[1].node.children[2]
            collect(tail, [[direction,0,0,0,0,direction,0,0,0,0,1,0,56,s*TRACK_Y,DATUM,1]])
            # Repeat the exported lining out beyond the station snap points.
            for end in (-1,1):
                start = 60
                for size in (8,4,16,16,16,16):
                    segment = load(f"model/railroad/bj_dkz4/tunnel/{size}m.mdl")
                    x = end*(start+size/2)
                    for child in segment.lods[1].node.children.values():
                        if child.name != "concrete_track":
                            collect(child, [[direction,0,0,0,0,direction,0,0,0,0,1,0,x,s*TRACK_Y,DATUM,1]])
                    start += size
    ui = len(items)
    for i in range(6):
        train = load(f"model/vehicle/train/bj_dkz4_s410/s410{i+1}.mdl")
        r = -1 if i == 5 else 1
        collect(train.lods[1 if i == 0 else 2].node,
                [[r,0,0,0,0,r,0,0,0,0,1,0,(2.5-i)*19.52,-TRACK_Y,DATUM+.53,1]])
    MANIFEST.write_text(json.dumps([items, labels, ui]))


if __name__ == "__main__" and "bpy" not in sys.modules:
    manifest()
    sys.exit()

import bpy
from mathutils import Matrix, Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.render.resolution_percentage = 100
scene.cycles.samples = 8
scene.cycles.max_bounces = 5
scene.cycles.transparent_max_bounces = 12
scene.cycles.use_denoising = True
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.world = bpy.data.worlds.new("Overcast")
scene.world.color = (.75, .84, 1)
cache = {}


def mat(name, color=None):
    if name in cache:
        return cache[name]
    material = bpy.data.materials.new(name)
    cache[name] = material
    material.use_nodes = True
    tree = material.node_tree
    shader = tree.nodes.get('Principled BSDF')
    base = Path(name).stem
    if color:
        shader.inputs["Base Color"].default_value = [*[(c/255)**2.2 for c in color], 1]
    else:
        image = tree.nodes.new("ShaderNodeTexImage")
        file = {"structure":"surface", "lights":"surface"}.get(base, base)
        folder = "tracks/bj_dkz4" if base in ("conductor","lining","concrete") else Path("models")/Path(name).parent
        image.image = bpy.data.images.load(str(ROOT/"textures"/folder/(file+".tga")))
        image.interpolation = "Linear" if base in ("lining","concrete") else "Closest"
        tree.links.new(image.outputs["Color"], shader.inputs["Base Color"])
        if base == "glass":
            shader.inputs["Alpha"].default_value = .37
            shader.inputs["Roughness"].default_value = .15
        if base in ("lights", "halogen", "tail_led"):
            tree.links.new(image.outputs["Color"], shader.inputs["Emission Color"])
            shader.inputs["Emission Strength"].default_value = 3
    return material


def obj(name, verts, faces, mats, ids):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    for m in mats:
        mesh.materials.append(m)
    mesh.polygons.foreach_set("material_index", ids)
    result = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(result)
    return result


def matrix(m):
    return Matrix([m[i:i+4] for i in range(0,16,4)]).transposed()


def import_mesh(item):
    file = item["mesh"]
    raw = (ROOT/"models/mesh"/(file+".blob")).read_bytes()
    def values(key, fmt):
        return list(struct.iter_unpack("<"+fmt, raw[key["offset"]:key["offset"]+key["count"]]))
    pos, uv = item["attrs"]
    uvs = values(uv, "2f")
    tris, ids, mapped = [], [], []
    for i, (ip, it) in enumerate(item["slots"]):
        part = values(ip, "3I")
        tris.extend(part)
        ids.extend([i]*len(part))
        mapped.extend(f for index, in values(it, "I") for f in uvs[index])
    instance = obj(file, values(pos,"3f"), tris, [mat(m) for m in item["materials"]], ids)
    instance.data.uv_layers.new().data.foreach_set("uv", mapped)
    result = Matrix.Identity(4)
    for t in item["transforms"]:
        result = result @ matrix(t)
    instance.matrix_world = result


def context(half=None):
    # Approximate the stock bed and running rails for previews only.
    mesh = Mesh()
    icon = half is not None
    if not icon:
        half = 136 if UNDER else 64
    for s in ((0,) if icon else (-1, 1)):
        y = s*TRACK_Y
        box(mesh, (0, y, DATUM+.13), (2*half, 4.1, .26), 0)
        for i in range(3*half):
            box(mesh, (-half+(i+.5)*2/3, y, DATUM+.315), (.24, 2.6, .13), 8)
        for dy in (-.7525, .7525):
            box(mesh, (0, y+dy, DATUM+.45), (2*half, .076, .15), 1)
            box(mesh, (0, y+dy, DATUM+.51), (2*half, .074, .04), 4)
    palette = [mat(str(i), c) for i, (c, _) in enumerate(PALETTE)]+[mat("Tie", (170,165,155))]
    return obj("Tracks", [p[0] for p in mesh.vertices],
               [mesh.indices[i:i+3] for i in range(0, len(mesh.indices), 3)], palette,
               [int(mesh.vertices[i][1][0]*8) for i in mesh.indices[::3]])


items, labels, ui = json.loads(MANIFEST.read_text())
for item in items[:ui]:
    import_mesh(item)
tracks = context()
bpy.ops.object.camera_add()
cam = scene.camera = bpy.context.object
bpy.ops.object.light_add(type="SUN", rotation=(radians(36), radians(22), radians(15)))
sun = bpy.context.object
sun.data.energy = 3.4
sun.data.angle = .15


def render(path, loc, target, scale, width=1440, height=810, ortho=False):
    cam.location = loc
    cam.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    cam.data.type = "ORTHO" if ortho else "PERSP"
    if ortho:
        cam.data.ortho_scale = scale
    else:
        cam.data.lens = scale
    scene.render.resolution_x, scene.render.resolution_y = width, height
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def render_portals():
    single_track = context(18)
    # Preview only: a dark continuation where the game generates terrain and tunnel walls.
    bpy.ops.mesh.primitive_cube_add(location=(19,0,5))
    backdrop = bpy.context.object
    backdrop.scale = (.12,10,6)
    dark = mat("Inside",(12,15,17))
    dark.node_tree.nodes.get("Principled BSDF").inputs["Specular IOR Level"].default_value = 0
    backdrop.data.materials.append(dark)
    bpy.ops.mesh.primitive_cube_add(location=(13.5,0,8.58))
    bpy.context.object.scale = (6,10,.5)
    bpy.context.object.data.materials.append(dark)
    sun.rotation_euler = (radians(18),radians(-36),radians(6))
    scene.render.film_transparent = True
    for single in (True,False):
        single_track.hide_render, tracks.hide_render = not single, single
        for ob in scene.objects:
            if "/portal/" in ob.name:
                ob.hide_render = ("single_" in ob.name) != single
            elif "railroad/bj_dkz4/16m" in ob.name:
                ob.hide_render = (ob.location.y == 0) != single
        if not single:
            ui_dir = ROOT/"textures/ui/tunnels"
            ui_dir.mkdir(parents=True,exist_ok=True)
            scene.render.image_settings.file_format = "TARGA_RAW"
            scene.render.image_settings.color_mode = "RGBA"
            for f,suffix in ((1,""),(2,"@2x")):
                render(ui_dir/("bj_dkz4_metro"+suffix+".tga"),(-30,0,5.2),(0,0,5.2),17.6,60*f,38*f,True)
        scene.render.image_settings.file_format = "PNG"
        stem = "single" if single else "double"
        render(BUILD/("portal_"+stem+".png"),(-21,-4,6.5),(0,0,4.96),37,1120,700)


if NAME == "portal":
    render_portals()
    sys.exit()


def tunnel_icon():
    from build_tunnel import section
    for item in scene.objects:
        if item.type in ("MESH","FONT","LIGHT"):
            item.hide_render = True
    # Isolate the first eight metres of the positive approach for the menu.
    for item in items[:ui]:
        t = item["transforms"][0]
        if t[12:15] == [64, TRACK_Y, DATUM]:
            import_mesh(dict(item, transforms=[t[:12]+[0,0,DATUM,1]]+item["transforms"][1:]))
    context(6)
    inner, outer = section(), section(.34)
    verts = [(x,y,DATUM+z) for x,profile in ((4,inner),(4,outer),(-4,outer)) for y,z in profile]
    n = len(inner)
    faces = [(i,i+1,i+n+1,i+n) for i in range(2*n) if (i+1)%n]
    obj("Portal",verts,faces,[mat("Trim",(194,202,202)),mat("Arch",(92,112,127))],
        [0]*(n-1)+[1]*(n-1))
    scene.world.color = (.34,.40,.48)
    sun.hide_render = False
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "TARGA_RAW"
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.exposure = .6
    for factor,suffix in ((1,""),(2,"@2x")):
        path = ROOT/"textures/ui/tracks"/("bj_dkz4_tunnel"+suffix+".tga")
        render(path,(19,10,DATUM+7.4),(1,0,DATUM+2.78),13,120*factor,75*factor,True)
    scene.render.image_settings.file_format = "PNG"
    render(BUILD/"tunnel_icon.png",(19,10,DATUM+7.4),(1,0,DATUM+2.78),13,240,150,True)


def portal_icon():
    import bmesh
    copies = []
    for original in list(scene.objects):
        if original.type != "MESH":
            continue
        original.hide_render = True
        if NAME+"_" not in original.name:
            continue
        cut = bmesh.new()
        cut.from_mesh(original.data)
        outside = [v for v in cut.verts if abs(v.co.x-ENTRY_X) > 3 or
                   v.co.y > -LIP+8.6 or v.co.z < -.42]
        bmesh.ops.delete(cut,geom=outside,context="VERTS")
        duplicate = original.copy()
        duplicate.data = original.data.copy()
        cut.to_mesh(duplicate.data)
        cut.free()
        duplicate.hide_render = False
        scene.collection.objects.link(duplicate)
        copies.append(duplicate)
    return copies


icons = portal_icon() if UNDER and not TUNNEL else []
scene.render.film_transparent = True
scene.render.image_settings.file_format = "TARGA_RAW"
scene.render.image_settings.color_mode = "RGBA"
for factor, suffix in ([] if TUNNEL else [(1, ""), (2, "@2x")]):
    path = ROOT/"textures/ui/construction/station/rail"/("bj_dkz4_"+NAME+suffix+".tga")
    path.parent.mkdir(exist_ok=True, parents=True)
    if UNDER:
        target = (ENTRY_X, -LIP+2.9, 1.9)
        render(path, Vector(target)+Vector((12,-12,6)), target, 14.3, 120*factor, 75*factor, True)
    else:
        render(path, (94,-52,43), (0,0,6.3 if ISLAND else 8.5), 87, 120*factor, 75*factor, True)
for item in scene.objects:
    item.hide_render = item in icons
scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
for item in items[ui:]:
    import_mesh(item)

# Sample name only in Blender. The game fills STATION_NAME from the save.
font = Path("C:/Windows/Fonts/msyhbd.ttc")
if font.exists():
    face = bpy.data.fonts.load(str(font))
    for t in labels:
        bpy.ops.object.text_add()
        label = bpy.context.object
        label.data.font = face
        label.data.body = SAMPLE
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.size = min(t[-1]*.94, t[-2]/13 if NAME=="bajiao" else t[-1])
        label.data.materials.append(mat("Letters", (255,255,255)))
        label.matrix_world = matrix(t) @ Matrix.Translation((t[16]/2,t[17]/2,0))
def pavement(x1,x2,y1,y2):
    obj("Pavement",[(x1,y1,-.006),(x2,y1,-.006),(x2,y2,-.006),(x1,y2,-.006)],
        [(0,1,2,3)], [mat("Plaza",(169,178,180))], [0])


if UNDER:
    cut = LIP-7.6
    pavement(-2000,2000,-cut,cut)
    for s in (-1,1):
        pavement(-2000,2000,*sorted((s*LIP,s*2000)))
        start = -2000
        for x in ((-28,28) if ISLAND else (0,)):
            pavement(start,x-1.94,*sorted((s*cut,s*LIP)))
            start = x+1.94
        pavement(start,2000,*sorted((s*cut,s*LIP)))
else:
    pavement(-3000,3000,-3000,3000)
scene.cycles.samples = 12
if UNDER:
    if not TUNNEL:
        render(BUILD/(NAME+"_entrance.png"),(ENTRY_X+10,-LIP-12,6.8),(ENTRY_X,-LIP+1.7,1.73),39)
    scene.world.color = (.018,.021,.025)
    # Simulate bounce from the strip fixtures for the underground preview.
    for x in range(-54,60,12):
        for y in (-4.8,4.8) if ISLAND else (-6,6):
            bpy.ops.object.light_add(type="AREA", location=(x,y,DATUM+5.12))
            lamp = bpy.context.object.data
            lamp.shape = "RECTANGLE"
            lamp.size, lamp.size_y = 10, 1.2
            lamp.energy = 250
    scene.cycles.samples = 10
    if TUNNEL:
        scene.cycles.samples = 8
        scene.world.color = (.0003,.0004,.0006)
        # Keep the daylight sky beyond the last preview section out of frame.
        obj("Distant darkness",[(137,-20,-24),(137,-20,-10),(137,20,-10),(137,20,-24)],
            [(0,1,2,3)], [mat("Darkness",(0,0,0))], [0])
        # Place bounce lights at the actual fixtures in each oriented block.
        for item in list(scene.objects):
            if "/tunnel/" not in item.name or "_lights_" not in item.name or item.location.x < 0:
                continue
            for i in range(0,len(item.data.vertices),24):
                p = sum((item.data.vertices[i+j].co for j in range(24)),Vector())/24
                p.y *= .82
                loc = item.matrix_world @ p
                bpy.ops.object.light_add(type="POINT",location=loc)
                lamp = bpy.context.object.data
                lamp.energy, lamp.shadow_soft_size = 38*min(1, (136-loc.x)/45)**2, .52
        scene.view_settings.exposure = 1.15
        if ISLAND:
            render(BUILD/"guomao_tunnel.png", (69,-TRACK_Y+.43,DATUM+2.26),
                   (53,-TRACK_Y,DATUM+2.34),21)
            render(BUILD/"guomao_portal.png",(53,5.48,DATUM+3.11),(62,7.54,DATUM+2.83),24)
            tunnel_icon()
        else:
            for item in scene.objects:
                if item.name.startswith("vehicle/train/"):
                    item.hide_render = True
            render(BUILD/"bajiao_tunnel.png", (53.5,1.02,DATUM+2.28),(61.5,0,DATUM+2.98),19)
        sys.exit()
    eye = -4.1 if ISLAND else -6.62
    render(BUILD/(NAME+".png"), (56.8,eye,DATUM+3.31),(38,eye+.76,DATUM+3.48),21)
    if not ISLAND:
        for item in scene.objects:
            if item.name.startswith("vehicle/train/"):
                item.hide_render = True
    render(BUILD/(NAME+"_across.png"), (18 if ISLAND else 22,eye,DATUM+3.31),
           (17 if ISLAND else 12,6.5,DATUM+3.42),22)
elif ISLAND:
    render(BUILD/"ground.png", (99,-85,46), (14,0,4), 38)
    render(BUILD/"ground_entrance.png", (35,-62,13), (0,-15,6), 34)
    scene.view_settings.exposure = 1.15
    render(BUILD/"ground_platform.png", (59.2,-2.7,3.35), (41,-4.15,3.78), 20)
    render(BUILD/"ground_tracks.png", (72,-2,4.6), (52,0,2.8), 22)
    render(BUILD/"ground_hall.png", (8,-7.4,8.73), (0,2,8.72), 21)
else:
    render(BUILD/"elevated.png", (106,-72,41), (16,0,8), 39)
    render(BUILD/"entrance.png", (24,-45,10), (0,-8,8), 34)
    scene.view_settings.exposure = 1.2
    render(BUILD/"platform.png", (59.55,-6.15,11.32), (43,-3.8,11.78), 23)
    render(BUILD/"tracks.png", (65,1.4,11.36), (52,-1.5,11.36), 26)
    render(BUILD/"lobby.png", (0,-13.8,1.76), (-1.6,-4,2.4), 19)
