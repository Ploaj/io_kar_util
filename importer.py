import bpy
from bpy_extras.io_utils import ImportHelper
from bpy.props import StringProperty
from bpy.types import Operator
import json
import bmesh

def from_engine_space(x, y, z):
    # Engine Y-up → Blender Z-up
    return (x, -z, y)

class IMPORT_OT_kdt(Operator, ImportHelper):
    bl_idname = "import_scene.kar_kdt"
    bl_label = "Import KAR Collision"

    filename_ext = ".kdt"
    filter_glob: StringProperty(
        default="*.kdt",
        options={'HIDDEN'}
    )

    def execute(self, context):
        with open(self.filepath, "r") as f:
            data = json.load(f)
            
        material_cache = {}

        for obj_data in data:
            import_collision_object(context, obj_data, material_cache)

        return {'FINISHED'}

def import_collision_object(context, obj_data, material_cache):

    # Create mesh and object
    mesh = bpy.data.meshes.new(obj_data["name"])
    obj = bpy.data.objects.new(obj_data["name"], mesh)
    context.collection.objects.link(obj)

    bm = bmesh.new()

    # Convert vertices to Blender space (Y-up -> Z-up)
    verts = [bm.verts.new(from_engine_space(*v)) for v in obj_data["vertices"]]

    bm.verts.ensure_lookup_table()  # needed for indexing

    # Assign materials to mesh first
    material_indices = []
    for mat_data in obj_data.get("materials", []):
        mat = get_or_create_collision_material(mat_data, material_cache)
        if mat.name not in mesh.materials:
            mesh.materials.append(mat)
        material_indices.append(mesh.materials.find(mat.name))

    # Create faces using BMesh (keeps degenerate triangles)
    for tri in obj_data["triangles"]:
        v0, v1, v2 = [verts[i] for i in tri["v"]]

        try:
            face = bm.faces.new((v0, v1, v2))
        except ValueError:
            # Face already exists; ignore duplicates
            face = bm.faces.get((v0, v1, v2))

        # Assign material
        if "mat" in tri:
            mat_index = material_indices[tri["mat"]]
            face.material_index = mat_index

    bm.to_mesh(mesh)
    bm.free()

    # Update mesh
    mesh.update()
    mesh.validate()  # optional; BMesh already keeps degenerate faces

    return obj

def collision_material_key(mat_data):
    return (
        mat_data["type"],
        mat_data["cmn"],
        mat_data["fric"],
        mat_data["r1"],
        mat_data["r2"],
        mat_data["seg"],
        mat_data["conv"],
        mat_data["conh"],
    )

def get_or_create_collision_material(mat_data, material_cache):
    key = collision_material_key(mat_data)

    if key in material_cache:
        return material_cache[key]

    mat = bpy.data.materials.new(
        name=f"COL_{mat_data['type']}"
    )
    mat.use_nodes = False

    if mat_data["type"] == "FLOOR":
        mat.diffuse_color = (0.0, 1.0, 0.0, 1.0)
    elif mat_data["type"] == "CEILING":
        mat.diffuse_color = (1.0, 0.0, 0.0, 1.0)
    elif mat_data["type"] == "WALL":
        mat.diffuse_color = (0.0, 0.0, 1.0, 1.0)

    k = mat.kd_collision
    k.is_enabled    = True;
    k.surface_type = mat_data["type"]
    k.common_type  = mat_data["cmn"]
    k.friction     = mat_data["fric"]
    k.restitution1 = mat_data["r1"]
    k.restitution2 = mat_data["r2"]
    k.is_segment_move = mat_data["seg"]
    k.conveyor_horizontal = mat_data["conh"]
    k.conveyor_vertical   = mat_data["conv"]

    material_cache[key] = mat
    return mat