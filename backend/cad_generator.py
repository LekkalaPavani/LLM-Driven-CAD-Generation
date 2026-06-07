import cadquery as cq
import uuid
import os


OUTPUT_DIR = "outputs"
SCRIPT_DIR = "generated_scripts"

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(SCRIPT_DIR, exist_ok=True)


def validate_positive(value, name):

    if value <= 0:
        raise ValueError(f"{name} must be positive")


def generate_cad(params):

    if "shape" not in params:
        raise ValueError("Shape not found in parameters")

    shape = params["shape"].lower()

    supported_shapes = [
        "box",
        "cylinder",
        "cone",
        "hollow_cylinder"
    ]

    if shape not in supported_shapes:
        raise ValueError(
            f"Unsupported shape: {shape}"
        )

    script = ""

    # =====================================================
    # BOX
    # =====================================================

    if shape == "box":

        required_fields = [
            "length",
            "width",
            "height"
        ]

        for field in required_fields:

            if field not in params:
                raise ValueError(
                    f"Missing parameter: {field}"
                )

            validate_positive(params[field], field)

        length = params["length"]
        width = params["width"]
        height = params["height"]

        model = (
            cq.Workplane("XY")
            .box(length, width, height)
        )

        script = f"""
import cadquery as cq

result = (
    cq.Workplane("XY")
    .box({length}, {width}, {height})
)
"""

    # =====================================================
    # CYLINDER
    # =====================================================

    elif shape == "cylinder":

        required_fields = [
            "radius",
            "height"
        ]

        for field in required_fields:

            if field not in params:
                raise ValueError(
                    f"Missing parameter: {field}"
                )

            validate_positive(params[field], field)

        radius = params["radius"]
        height = params["height"]

        model = (
            cq.Workplane("XY")
            .circle(radius)
            .extrude(height)
        )

        script = f"""
import cadquery as cq

result = (
    cq.Workplane("XY")
    .circle({radius})
    .extrude({height})
)
"""

    # =====================================================
    # CONE
    # =====================================================

    elif shape == "cone":

        required_fields = [
        "height",
        "radius1",
        "radius2"
    ]

        for field in required_fields:

            if field not in params:
                raise ValueError(
                    f"Missing parameter: {field}"
                )

            validate_positive(params[field], field)

        height = params["height"]
        radius1 = params["radius1"]
        radius2 = params["radius2"]

        model = cq.Workplane("XY").add(
        cq.Solid.makeCone(
            radius1,
            radius2,
            height
        )
    )

        script = f"""
import cadquery as cq

result = cq.Workplane("XY").add(
    cq.Solid.makeCone(
        {radius1},
        {radius2},
        {height}
    )
)
"""

    # =====================================================
    # HOLLOW CYLINDER
    # =====================================================

    elif shape == "hollow_cylinder":

        required_fields = [
            "outer_diameter",
            "inner_diameter",
            "height"
        ]

        for field in required_fields:

            if field not in params:
                raise ValueError(
                    f"Missing parameter: {field}"
                )

            validate_positive(params[field], field)

        outer_diameter = params["outer_diameter"]
        inner_diameter = params["inner_diameter"]
        height = params["height"]

        if inner_diameter >= outer_diameter:
            raise ValueError(
                "Inner diameter must be smaller than outer diameter"
            )

        outer_radius = outer_diameter / 2
        inner_radius = inner_diameter / 2

        model = (
            cq.Workplane("XY")
            .circle(outer_radius)
            .circle(inner_radius)
            .extrude(height)
        )

        script = f"""
import cadquery as cq

result = (
    cq.Workplane("XY")
    .circle({outer_radius})
    .circle({inner_radius})
    .extrude({height})
)
"""

    # =====================================================
    # EXPORT FILES
    # =====================================================

    file_id = str(uuid.uuid4())

    stl_file_name = f"{file_id}.stl"
    script_file_name = f"{file_id}.py"

    stl_path = os.path.join(
        OUTPUT_DIR,
        stl_file_name
    )

    script_path = os.path.join(
        SCRIPT_DIR,
        script_file_name
    )

    # Export STL
    cq.exporters.export(model, stl_path)

    # Save generated script
    with open(script_path, "w") as f:
        f.write(script)

    return {
        "stl_path": stl_path,
        "script_path": script_path
    }