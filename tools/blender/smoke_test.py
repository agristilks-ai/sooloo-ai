# TILKSWEB - Blender smoke test (SOP 02 pilot, step: local MP4 render)
# Builds a 4-second rotating cube, checks the rotation, renders frames,
# joins them into an MP4 with FFmpeg and checks the MP4 with FFprobe.
# Run:  blender -b -P tilksweb_smoke_test.py
import bpy, math, os, subprocess, shutil, time, json

# ---------- settings ----------
OUT = os.path.join(os.path.expanduser("~"), "Documents", "TILKSWEB_private", "smoke_test")
FPS, FRAMES = 30, 120          # 120 frames / 30 fps = 4 seconds
WIDTH, HEIGHT = 1280, 720
SAMPLES = 32
FRAMES_DIR = os.path.join(OUT, "frames")
MP4 = os.path.join(OUT, "tilksweb_smoke_test.mp4")
BLEND = os.path.join(OUT, "tilksweb_smoke_test.blend")
results = []

def report(step, ok, detail=""):
    results.append((step, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {step} {detail}", flush=True)

os.makedirs(FRAMES_DIR, exist_ok=True)
for f in os.listdir(FRAMES_DIR):
    if f.endswith(".png"):
        os.remove(os.path.join(FRAMES_DIR, f))

# ---------- empty scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.frame_start, scene.frame_end = 1, FRAMES
scene.render.fps = FPS
scene.render.resolution_x, scene.render.resolution_y = WIDTH, HEIGHT
scene.render.resolution_percentage = 100

# ---------- objects ----------
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1.2))
cube = bpy.context.active_object
cube.name = "TILKS_Cube"
bev = cube.modifiers.new("Bevel", "BEVEL")
bev.width, bev.segments = 0.08, 4
bpy.ops.object.shade_smooth()

mat = bpy.data.materials.new("Flame")
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
bsdf.inputs["Base Color"].default_value = (0.89, 0.37, 0.05, 1)   # brand orange
bsdf.inputs["Metallic"].default_value = 0.6
bsdf.inputs["Roughness"].default_value = 0.3
cube.data.materials.append(mat)
# one cream-coloured face so the rotation is visible to the eye
mark = bpy.data.materials.new("Marker")
mark.use_nodes = True
mark.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value = (0.9, 0.83, 0.74, 1)
cube.data.materials.append(mark)
for poly in cube.data.polygons:
    if poly.normal.x > 0.9:
        poly.material_index = 1

bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
floor = bpy.context.active_object
fmat = bpy.data.materials.new("Floor")
fmat.use_nodes = True
fmat.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value = (0.03, 0.025, 0.02, 1)
floor.data.materials.append(fmat)

bpy.ops.object.light_add(type="AREA", location=(3, -3, 5))
key = bpy.context.active_object
key.data.energy, key.data.size = 900, 3
key.rotation_euler = (math.radians(45), 0, math.radians(45))
bpy.ops.object.light_add(type="AREA", location=(-4, 2, 3))
rim = bpy.context.active_object
rim.data.energy, rim.data.size = 400, 2
rim.data.color = (0.95, 0.64, 0.23)
rim.rotation_euler = (math.radians(60), 0, math.radians(-120))

bpy.ops.object.camera_add(location=(6.5, -6.5, 3.6))
cam = bpy.context.active_object
track = cam.constraints.new("TRACK_TO")
track.target = cube
scene.camera = cam

world = bpy.data.worlds.new("World")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.01, 0.008, 0.006, 1)
scene.world = world

# ---------- animation: Z 0 -> 360 degrees, constant speed ----------
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
scene.frame_set(1)
cube.rotation_euler = (0, 0, 0)
cube.keyframe_insert(data_path="rotation_euler", index=2, frame=1)
cube.rotation_euler = (0, 0, math.radians(360))
cube.keyframe_insert(data_path="rotation_euler", index=2, frame=FRAMES)
# force constant speed (no slow start / slow stop)
from bpy_extras import anim_utils
ad = cube.animation_data
bag = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
for fc in bag.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = "LINEAR"

# ---------- check rotation at several frames ----------
checks, ok = [], True
for f in (1, 30, 60, 90, FRAMES):
    scene.frame_set(f)
    got = math.degrees(cube.rotation_euler.z)
    want = 360 * (f - 1) / (FRAMES - 1)
    checks.append(f"f{f}={got:.1f}")
    ok = ok and abs(got - want) < 0.5
report("Rotation keyframes", ok, " ".join(checks))
scene.frame_set(1)

# ---------- renderer: Cycles, GPU if available ----------
scene.render.engine = "CYCLES"
scene.cycles.samples = SAMPLES
scene.cycles.use_denoising = True
device = "CPU"
try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for dev_type in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = dev_type
            prefs.get_devices()
            gpus = [d for d in prefs.devices if d.type == dev_type]
            if gpus:
                for d in prefs.devices:
                    d.use = d.type == dev_type
                scene.cycles.device = "GPU"
                device = f"GPU {dev_type}: {gpus[0].name}"
                break
        except TypeError:
            pass
except Exception as e:
    print("GPU setup skipped:", e)
print("Render device:", device, flush=True)

scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(FRAMES_DIR, "frame_")
bpy.ops.wm.save_as_mainfile(filepath=BLEND)
report("Saved .blend", os.path.exists(BLEND), BLEND)

# ---------- render frames ----------
t0 = time.time()
bpy.ops.render.render(animation=True)
secs = time.time() - t0
pngs = sorted(f for f in os.listdir(FRAMES_DIR) if f.endswith(".png"))
report("Frames rendered", len(pngs) == FRAMES, f"{len(pngs)}/{FRAMES} in {secs:.0f}s ({secs/max(len(pngs),1):.1f}s/frame)")

# ---------- frames -> MP4 with FFmpeg ----------
ffmpeg, ffprobe = shutil.which("ffmpeg"), shutil.which("ffprobe")
if not ffmpeg or not ffprobe:
    report("FFmpeg/FFprobe found", False, "not on PATH")
else:
    r = subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-framerate", str(FPS),
                        "-i", os.path.join(FRAMES_DIR, "frame_%04d.png"),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                        "-pix_fmt", "yuv420p", MP4], capture_output=True, text=True)
    report("MP4 created", r.returncode == 0 and os.path.exists(MP4), r.stderr.strip()[:300])
    if os.path.exists(MP4):
        p = subprocess.run([ffprobe, "-v", "error", "-count_frames", "-select_streams", "v:0",
                            "-show_entries", "stream=codec_name,width,height,nb_read_frames:format=duration",
                            "-of", "json", MP4], capture_output=True, text=True)
        info = json.loads(p.stdout or "{}")
        s = (info.get("streams") or [{}])[0]
        dur = float(info.get("format", {}).get("duration", 0))
        good = (s.get("codec_name") == "h264" and s.get("width") == WIDTH and s.get("height") == HEIGHT
                and int(s.get("nb_read_frames", 0)) == FRAMES and abs(dur - FRAMES / FPS) < 0.1)
        report("FFprobe check", good, f"{s.get('codec_name')} {s.get('width')}x{s.get('height')} "
               f"{s.get('nb_read_frames')} frames {dur:.2f}s")

print("\n========== TILKSWEB SMOKE TEST ==========")
for step, ok in results:
    print(f"{'PASS' if ok else 'FAIL'}  {step}")
print("Device:", device)
print("Video:", MP4)
print("RESULT:", "ALL PASS" if results and all(o for _, o in results) else "SOMETHING FAILED")
