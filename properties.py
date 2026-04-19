import bpy
from bpy.props import (
    EnumProperty,
    FloatProperty,
    BoolProperty,
    PointerProperty,
    IntProperty,
)
from bpy.types import PropertyGroup

class KdCollisionProps(bpy.types.PropertyGroup):
    is_enabled: bpy.props.BoolProperty(
        name="Enable Collision",
        description="Enables this as a collision material.",
        default=False,
    )

    surface_type: bpy.props.EnumProperty(
        name="Surface Type",
        items=[
            ("NONE", "None", ""),
            ("FLOOR", "Floor", ""),
            ("CEILING", "Ceiling", ""),
            ("WALL", "Wall", ""),
            ("UNKNOWN", "Unknown", ""),
        ],
        default="FLOOR"
    )

    common_type: bpy.props.IntProperty(
        name="Common Type",
        description="The index in GrCommon of the data this material will use.",
        default=0,
        min = 0,
        max = 255,
    )

    friction: bpy.props.IntProperty(
        name="Rough Index",
        description="The roughness level of this material. This controls how fast you will stop when brakeing.",
        default=0,
        min = 0,
        max = 3,
    )

    restitution1: bpy.props.IntProperty(
        name="Restitution Reflect Index",
        description="The lookup value used for landing reflect type as defined in the stage node.",
        default=0,
        min = 0,
        max = 7,
    )

    restitution2: bpy.props.IntProperty(
        name="Restitution Force Index",
        description="The lookup value used for coef of restitution as defined in the stage node.",
        default=0,
        min = 0,
        max = 7,
    )

    is_segment_move: bpy.props.BoolProperty(
        name="Segment Move",
        description="Mark this for collision materials that are intended to be animated. This property prevents the game from using the lookup tree, which results in slower collision lookup time.",
        default=False,
    )

    conveyor_horizontal: bpy.props.EnumProperty(
        name="Conveyor Direction",
        description="Horizontal conveyor movement direction",
        items=[
            ("NONE", "None", ""),
            ("LEFT", "Left", ""),
            ("RIGHT", "Right", ""),
        ],
        default="NONE"
    )

    conveyor_vertical: bpy.props.EnumProperty(
        name="Conveyor Direction",
        description="Vertical conveyor movement direction",
        items=[
            ("NONE", "None", ""),
            ("FORWARD", "Forward", ""),
            ("BACKWARD", "Backward", ""),
        ],
        default="NONE"
    )

    # TODO: other flags