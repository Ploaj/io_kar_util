import bpy
from bpy.types import Panel

class MATERIAL_PT_Collision(Panel):
    bl_label = "KAR Collision"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_context = "material"

    @classmethod
    def poll(cls, context):
        return context.material is not None

    def draw(self, context):
        mat = context.material
        col = mat.kd_collision
        layout = self.layout

        layout.prop(col, "is_enabled")

        # Disable + hide the rest unless enabled
        if not col.is_enabled:
            return

        layout.prop(col, "surface_type")
        layout.prop(col, "common_type")
        layout.prop(col, "friction")
        layout.prop(col, "restitution1")
        layout.prop(col, "restitution2")
        layout.prop(col, "is_segment_move")
        layout.prop(col, "conveyor_horizontal")
        layout.prop(col, "conveyor_vertical")

# class OBJECT_PT_GameObject(Panel):
#     bl_label = "Game Engine"
#     bl_idname = "OBJECT_PT_game_object"
#     bl_space_type = 'PROPERTIES'
#     bl_region_type = 'WINDOW'
#     bl_context = "object"

#     @classmethod
#     def poll(cls, context):
#         return context.object is not None

#     def draw(self, context):
#         layout = self.layout
#         obj = context.object
#         game = obj.game

#         layout.prop(game, "export")
#         layout.prop(game, "object_type")

#         if game.object_type == "SPAWN":
#             layout.prop(game, "radius")

#         elif game.object_type == "COLLIDER":
#             layout.label(text="Uses mesh geometry")