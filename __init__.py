bl_info = {
    "name": "Kirby Air Ride Utilities",
    "author": "Ploaj",
    "version": (1, 0, 0),
    "blender": (4, 1, 0),
    "location": "File > Import",
    "category": "Import-Export",
}

import bpy
from .properties import KdCollisionProps
from .ui import MATERIAL_PT_Collision
from .exporter import EXPORT_OT_kdt
from .importer import IMPORT_OT_kdt

from bpy.types import Operator

class RELOAD_OT(Operator):
    bl_idname = "plugins.kar"
    bl_label = "Reload KAR Plugin"

    def execute(self, context):
        reload();
        return {'FINISHED'}
    
def menu_func_edit(self, context):
    self.layout.operator(
        RELOAD_OT.bl_idname,
        text="Reload KAR Plugin"
    )

def menu_func_import(self, context):
    self.layout.operator(
        IMPORT_OT_kdt.bl_idname,
        text="KAR Collision (.kdt)"
    )

def menu_func_export(self, context):
    self.layout.operator(
        EXPORT_OT_kdt.bl_idname,
        text="KAR Collision (.kdt)"
    )

# List of submodules to reload
submodules = ["importer", "exporter", "operators", "properties", "ui", "schema"]

classes = (
    KdCollisionProps,
    MATERIAL_PT_Collision,
    EXPORT_OT_kdt,
    IMPORT_OT_kdt,
    RELOAD_OT,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Material.kd_collision = bpy.props.PointerProperty(
        type=KdCollisionProps
    )

    bpy.types.TOPBAR_MT_file_import.append(menu_func_import)
    bpy.types.TOPBAR_MT_file_export.append(menu_func_export)
    bpy.types.TOPBAR_MT_edit.append(menu_func_edit)

def unregister():
    bpy.types.TOPBAR_MT_file_import.remove(menu_func_import)
    bpy.types.TOPBAR_MT_file_export.remove(menu_func_export)
    bpy.types.TOPBAR_MT_edit.remove(menu_func_edit)

    if hasattr(bpy.types.Material, "kd_collision"):
        del bpy.types.Material.kd_collision

    for cls in reversed(classes):
        if cls in bpy.types.__dict__:
            bpy.utils.unregister_class(cls)

def reload():
    unregister()
    register()

def test():
    reload()