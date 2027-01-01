"""Render track-menu icons with Blender in background mode, from original geometry."""
from pathlib import Path
import sys
from math import radians, pi, cos, sin
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_third_rail import Mesh, box, conductor, PALETTE, ROOT

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 12
scene.cycles.use_denoising = True
scene.render.film_transparent = True
scene.render.resolution_percentage = 100
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
world = bpy.data.worlds.new("Sky")
world.color = (.65, .74, .85)
scene.world = world


def material(name, rgb, metal=0.0, rough=.6):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = [*[(x/255)**2.2 for x in rgb], 1]
    shader.inputs["Metallic"].default_value = metal
    shader.inputs["Roughness"].default_value = rough
    return mat


palette = [material(str(i), color, props[0]/255, 1-props[1]/255)
           for i, (color, props) in enumerate(PALETTE)]
palette.extend([material("concrete", (178, 176, 170)), material("rust", (111, 80, 57))])


def display(name, shape):
    geom = bpy.data.meshes.new(name)
    geom.from_pydata([v[0] for v in shape.vertices], [],
                     [shape.indices[i:i+3] for i in range(0, len(shape.indices), 3)])
    for mat in palette:
        geom.materials.append(mat)
    for tri in geom.polygons:
        tri.material_index = int(shape.vertices[tri.vertices[0]][1][0]*len(PALETTE))
    obj = bpy.data.objects.new(name, geom)
    scene.collection.objects.link(obj)
    return obj


def segment(length):
    # Original simplified ties and running rails for the icon only.
    shape = Mesh()
    for i in range(round(length*1.5)):
        x = -length/2 + (i+.5)*2/3
        box(shape, (x, 0, .315), (.26, 2.6, .13), 8)
        for y in (-.7525, .7525):
            box(shape, (x, y, .395), (.18, .34, .03), 0)
            for offset in (-.117, .117):
                box(shape, (x, y+offset, .423), (.072, .045, .041), 1)
    for y in (-.7525, .7525):
        box(shape, (0, y, .409), (length, .156, .03), 9)
        box(shape, (0, y, .462), (length, .035, .076), 9)
        box(shape, (0, y, .51), (length, .073, .04), 4)
    return [display("Concrete ties", shape), display("DC 750 V", conductor(length, 0, False))]


def camera(target, vector, scale):
    scene.camera.location = Vector(target)+Vector(vector)
    scene.camera.rotation_euler = (-Vector(vector)).to_track_quat('-Z', 'Y').to_euler()
    scene.camera.data.ortho_scale = scale


bpy.ops.object.camera_add()
scene.camera = bpy.context.object
scene.camera.data.type = "ORTHO"
bpy.ops.object.light_add(type="SUN", rotation=(radians(22), radians(-36), radians(12)))
sun = bpy.context.object
sun.data.energy = 3
sun.data.angle = .15
bpy.ops.object.light_add(type="SUN", rotation=(radians(-65), radians(15), radians(-18)))
bpy.context.object.data.energy = 1.7
bpy.context.object.data.angle = .45
ui = ROOT / "textures/ui/tracks"
ui.mkdir(parents=True, exist_ok=True)
name = "bj_dkz4_third_rail"
objects = segment(4)
camera((0, .16, .48), (5, 7, 8), 5.3)


def badge(points, color, depth):
    mesh = bpy.data.meshes.new("Power")
    mesh.from_pydata([(-1.88+x, .98+y, depth) for x, y in points], [], [list(range(len(points)))])
    tag = bpy.data.objects.new("Power", mesh)
    scene.collection.objects.link(tag)
    tag.parent = scene.camera
    mat = material("Enamel", color)
    surf = mat.node_tree.nodes.get("Principled BSDF")
    surf.inputs["Emission Color"].default_value = [*[(x/255)**2.2 for x in color], 1]
    surf.inputs["Emission Strength"].default_value = 1.2
    mesh.materials.append(mat)
    tag.visible_shadow = False
    objects.append(tag)


disc = [(.51*cos(i*pi/32), .51*sin(i*pi/32)) for i in range(64)]
ink = (18, 24, 28)
scene.render.image_settings.file_format = 'TARGA_RAW'
scene.render.image_settings.color_mode = "RGBA"


def render_icons(variant):
    for factor, suffix in [(2, "@2x"), (1, "")]:
        scene.render.resolution_x, scene.render.resolution_y = 120*factor, 75*factor
        path = ui / (name + variant + suffix + ".tga")
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        if not variant:
            (ui / (name + "_module_catenary" + suffix + ".tga")).write_bytes(path.read_bytes())
            (ui / ("bj_dkz4_station_track" + suffix + ".tga")).write_bytes(path.read_bytes())
    for obj in objects[2:]:
        obj.hide_render = True


badge(disc, (242, 161, 18), -2)
badge([(.15,.41), (-.24,-.03), (-.04,-.03), (-.14,-.41),
       (.24,.04), (.045,.04)], ink, -1.99)
render_icons("")
objects[1].hide_render = True
badge(disc, (255, 103, 40), -2)
for x in (-.25, .25):
    badge([(x-.145,-.095), (x+.145,-.095), (x+.145,.095), (x-.145,.095)], ink, -1.99)
render_icons("_gap")

# A close-up to review mounting and shoe clearance outside the game.
for obj in objects:
    obj.hide_render = True
segment(16)
bed = Mesh()
box(bed, (0, 0, .14), (16, 4, .28), 0)
display("Bed", bed)
camera((0, .56, .54), (8, -5, 4.8), 4.7)
scene.render.image_settings.file_format = "PNG"
scene.render.resolution_x, scene.render.resolution_y = 1120, 630
scene.cycles.samples = 16
(ROOT.parent / "build").mkdir(exist_ok=True)
scene.render.filepath = str(ROOT.parent / "build/third_rail.png")
bpy.ops.render.render(write_still=True)
