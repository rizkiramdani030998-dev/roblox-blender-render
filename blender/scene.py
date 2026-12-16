
import bpy
import os
import json
import math
from mathutils import Vector

# Read scene configuration from GitHub Actions
spec = json.loads(os.environ.get("SCENE_SPEC", "{}"))
duration = max(3, min(15, int(os.environ.get("DURATION", "3"))))

# Reset scene
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def make_material(name, color):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*[int(color[i:i+2], 16)/255 for i in (1, 3, 5)], 1)
    return mat

def cube(name, location, scale, color):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(make_material(name + "_mat", color))
    return obj

# Background and ground
bg = spec.get("background_color", "#AFC4D5")
cube("Ground", (0, 0, -0.2), (12, 12, 0.3), "#78916F")

# Roblox-style block character
char = spec.get("character", {})
skin = char.get("skin_color", "#C89E62")
shirt = char.get("shirt_color", "#20263D")
pants = char.get("pants_color", "#151515")

cube("Body", (0, 0, 1.8), (1.0, 0.55, 1.0), shirt)
cube("Head", (0, 0, 2.65), (0.72, 0.65, 0.72), skin)
cube("Left Leg", (-0.25, 0, 0.75), (0.38, 0.48, 0.85), pants)
cube("Right Leg", (0.25, 0, 0.75), (0.38, 0.48, 0.85), pants)
cube("Left Arm", (-0.7, 0, 1.85), (0.35, 0.45, 0.9), skin)
cube("Right Arm", (0.7, 0, 1.85), (0.35, 0.45, 0.9), skin)

# Simple face
cube("Left Eye", (-0.17, -0.331, 2.72), (0.08, 0.025, 0.08), "#202020")
cube("Right Eye", (0.17, -0.331, 2.72), (0.08, 0.025, 0.08), "#202020")

# Props
for prop in char.get("props", []):
    cube(
        prop.get("name", "Prop"),
        prop.get("location", [1, 0, 0.5]),
        prop.get("scale", [1, 1, 1]),
        prop.get("color", "#98704A")
    )

# Lighting
bpy.ops.object.light_add(type="AREA", location=(0, -5, 8))
light = bpy.context.object
light.data.energy = 1500
light.data.shape = "DISK"
light.data.size = 6

# Camera
bpy.ops.object.camera_add(location=(4, -8, 4))
camera = bpy.context.object
direction = Vector((0, 0, 1.5)) - camera.location
camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
camera.data.lens = 45
scene = bpy.context.scene
scene.camera = camera

# Animation
scene.frame_start = 1
scene.frame_end = duration * 24
char_body = bpy.data.objects["Body"]
char_body.location.z = 1.8
char_body.keyframe_insert(data_path="location", frame=1)
char_body.location.z = 2.0
char_body.keyframe_insert(data_path="location", frame=12)
char_body.location.z = 1.8
char_body.keyframe_insert(data_path="location", frame=24)

# Render settings: vertical video
scene.render.engine = "BLENDER_EEVEE"

scene.render.resolution_x = 720
scene.render.resolution_y = 1280
scene.render.resolution_percentage = 100

scene.render.fps = 24

# Blender 5.0: set media type before FFMPEG
scene.render.image_settings.media_type = "VIDEO"
scene.render.image_settings.file_format = "FFMPEG"

# MP4 settings
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
scene.render.ffmpeg.ffmpeg_preset = "GOOD"

# Output
scene.render.filepath = "output/roblox_render.mp4"

scene.world.color = (0.35, 0.35, 0.35)

os.makedirs("output", exist_ok=True)

# Render animation
bpy.ops.render.render(animation=True)
