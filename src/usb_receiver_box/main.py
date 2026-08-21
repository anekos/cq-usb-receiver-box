import cadquery as cq
from click_cadquery import BuildParam
from click_cadquery.git import version_number as ver


class Param(BuildParam):
    hole_width: float = 14.0
    hole_depth: float = 4.6
    hole_height: float = 13.0

    columns: int = 6
    rows: int = 6

    margin: float = 5.0
    spacing_x: float = 6.0
    spacing_y: float = 7.0

    @property
    def filename(self) -> str:
        return f"v{ver()}-{self.columns}x{self.rows}.stl"


def build(param: Param) -> cq.Workplane:
    result = cq.Workplane("XY")

    width = (
        param.margin * 2
        + param.hole_width * param.columns
        + param.spacing_x * (param.columns - 1)
    )
    depth = (
        param.margin * 2
        + param.hole_depth * param.rows
        + param.spacing_y * (param.rows - 1)
    )
    height = param.hole_height + 2

    print(f"Width x Depth: {width} x {depth}")

    result = result.box(width, depth, height).edges("|Z").fillet(2)

    # Dril square holes with {hole_width x hole_depth}
    for col in range(param.columns):
        for row in range(param.rows):
            x = (
                -width / 2
                + param.margin
                + param.hole_width / 2
                + col * (param.hole_width + param.spacing_x)
            )
            y = (
                -depth / 2
                + param.margin
                + param.hole_depth / 2
                + row * (param.hole_depth + param.spacing_y)
            )
            hole_box = (
                cq.Workplane("XY")
                .box(param.hole_width, param.hole_depth, param.hole_height)
                .translate((x, y, (height - param.hole_height) / 2))
            )
            hole_box = hole_box.edges("|Z").fillet(0.5)
            result = result.cut(hole_box)

    return result
