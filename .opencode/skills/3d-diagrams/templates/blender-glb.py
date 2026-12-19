#!/usr/bin/env python3
"""
templates/blender-glb.py
Part of the "3D Diagrams" skill.

Exports a simple 3D primitive as GLB so GitHub can preview it inline in its
built-in 3D model viewer.

Prerequisites:
    pip install trimesh   # or use Blender's bundled Python directly

Usage:
    # With trimesh (standalone Python):
    python templates/blender-glb.py

    # Or run inside Blender:
    blender --background --python templates/blender-glb.py
"""

# ---------------------- EDIT HERE ----------------------
OBJECT_TYPE = "cube"        # "cube", "sphere", "cylinder", or "cone"
SIZE = 2.0                  # overall size
EXPORT_PATH = "diagram.glb" # output file
# ---------------------- EDIT HERE ----------------------


def make_trimesh_object(obj_type, size):
    import trimesh

    if obj_type == "cube":
        return trimesh.creation.box(extents=[size, size, size])
    if obj_type == "sphere":
        return trimesh.creation.icosphere(subdivisions=3, radius=size / 2)
    if obj_type == "cylinder":
        return trimesh.creation.cylinder(radius=size / 2, height=size)
    if obj_type == "cone":
        return trimesh.creation.cone(radius=size / 2, height=size)
    raise ValueError(f"Unknown object type: {obj_type}")


def export_with_trimesh(obj_type, size, path):
    mesh = make_trimesh_object(obj_type, size)
    mesh.export(path)
    print(f"Wrote {path}")


def export_with_blender(obj_type, size, path):
    import bpy

    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()

    if obj_type == "cube":
        bpy.ops.mesh.primitive_cube_add(size=size)
    elif obj_type == "sphere":
        bpy.ops.mesh.primitive_uv_sphere_add(radius=size / 2)
    elif obj_type == "cylinder":
        bpy.ops.mesh.primitive_cylinder_add(radius=size / 2, depth=size)
    elif obj_type == "cone":
        bpy.ops.mesh.primitive_cone_add(radius1=size / 2, depth=size)

    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB")
    print(f"Wrote {path}")


def main():
    try:
        export_with_trimesh(OBJECT_TYPE, SIZE, EXPORT_PATH)
    except ImportError:
        print("trimesh not available; trying Blender's bpy...")
        try:
            export_with_blender(OBJECT_TYPE, SIZE, EXPORT_PATH)
        except ImportError:
            print("error: neither trimesh nor bpy is available", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    import sys
    main()
