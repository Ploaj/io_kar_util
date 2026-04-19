import bpy
from bpy_extras.io_utils import ExportHelper
from bpy.props import StringProperty
from bpy.types import Operator
import json

def to_engine_space(v):
    # Blender Z-up → Y-up
    return (v.x, v.z, -v.y)

class EXPORT_OT_kdt(Operator, ExportHelper):
    bl_idname = "export_scene.kar_kdt"
    bl_label = "Export KAR Collision"

    filename_ext = ".kdt"
    filter_glob: StringProperty(
        default="*.kdt",
        options={'HIDDEN'}
    )

    def execute(self, context):
        output = export_scene(context.scene)
        with open(self.filepath, "w") as text_file:
            json.dump(output, text_file, indent=4)
        return {'FINISHED'}

def export_scene(scene):
    exported = []

    for obj in scene.objects:
        if obj.type != "MESH":
            continue

        exported.append(export_collision_mesh(obj))

    return {
        "collisions": exported
    }

def export_collision_mesh(obj):
    mesh = obj.data
    mesh.calc_loop_triangles()  # Ensure triangles are calculated

    vertices = [obj.matrix_world @ v.co for v in mesh.vertices]
    materials = []
    material_map = {}  # Material -> index
    triangles = []

    # Loop through triangles
    for tri in mesh.loop_triangles:
        mat_index = tri.material_index

        if mat_index >= len(mesh.materials):
            continue

        mat = mesh.materials[mat_index]

        if not hasattr(mat, "kd_collision"):
            continue

        # Deduplicate material
        if mat not in material_map:
            k = mat.kd_collision
            material_map[mat] = len(materials)

            materials.append({
                "type": k.surface_type,
                "cmn":  k.common_type,
                "fric": k.friction,
                "r1":   k.restitution1,
                "r2":   k.restitution2,
                "seg":  k.is_segment_move,
                "conh": k.conveyor_horizontal,
                "conv": k.conveyor_vertical,
            })

        triangles.append({
            "v": list(tri.vertices),
            "mat": material_map[mat]
        })
    
    parent = ""
    # if mesh.parent_type == 'BONE':
    #     parent = mesh.parent_bone
    #     print("Mesh is parented to bone:", mesh.parent_bone)
    #     print("Armature object:", mesh.parent)  # The armature object itself
    # else:
    #     print("Mesh is not parented to a bone")

    return {
        "name": obj.name,
        "parent": parent,
        "vertices": [to_engine_space(v) for v in vertices],
        "materials": materials,
        "triangles": triangles
    }