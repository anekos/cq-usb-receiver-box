import cadquery as cq
from click_cadquery.git import version_number as ver
from pydantic import BaseModel


class Param(BaseModel):
    width: float = 100.0
    height: float = 100.0

    @property
    def filename(self) -> str:
        return f"v{ver()}-{self.width}x{self.height}.stl"


def build(param: Param) -> cq.Workplane:
    result = cq.Workplane("XY")
    result = result.polyline(
        [
            (0, 0),
            (param.width, 10),
            (param.height, 20),
            (0, 0),
        ]
    )
    result = result.close()
    result = result.extrude(10)

    return result
