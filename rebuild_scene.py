"""Rebuild both Isaac Sim entry scenes from the workcell layer and object models."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def vector3(values):
    x, y, z = values
    if not all(math.isfinite(v) for v in (x, y, z)):
        raise ValueError("Placement must contain three finite values in metres")
    return f"({x}, {y}, {z})"


def rebuild(name, fixture, layout):
    model = fixture["model"]
    if not (ROOT / "assets/objects" / model).is_file():
        raise FileNotFoundError(model)
    yaw = float(fixture["yaw_deg"])
    if not math.isfinite(yaw):
        raise ValueError("Fixture yaw must be finite")
    # Paths in the USD are relative to scenes/, regardless of the caller's directory.
    scene = f'''#usda 1.0
(
    defaultPrim = "World"
    metersPerUnit = 1
    upAxis = "Z"
    startTimeCode = 0
    endTimeCode = 1000000
    timeCodesPerSecond = 20
    subLayers = [@../layout/workcell.usda@]
)

over "World"
{{
    def Xform "Sleeve" (prepend references = @../assets/objects/sleeve.usdc@)
    {{
        double3 xformOp:translate = {vector3(layout["sleeve_center_m"])}
        uniform token[] xformOpOrder = ["xformOp:translate"]
    }}

    def Xform "Fixture" (prepend references = @../assets/objects/{model}@)
    {{
        double3 xformOp:translate = {vector3(layout["fixture_center_m"])}
        float xformOp:rotateZ = {yaw}
        uniform token[] xformOpOrder = ["xformOp:translate", "xformOp:rotateZ"]
    }}
}}
'''
    path = ROOT / "scenes" / f"{name}.usda"
    path.parent.mkdir(exist_ok=True)
    path.write_text(scene, encoding="utf-8")
    print(path.relative_to(ROOT))


if __name__ == "__main__":
    layout = json.loads((ROOT / "layout/placements.json").read_text(encoding="utf-8"))
    for name, fixture in layout["fixtures"].items():
        rebuild(name, fixture, layout)
