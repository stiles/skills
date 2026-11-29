"""Check TikTok slide exports against the safe box and the header, stage and footer zones.

    python validate.py slide.png
    python validate.py slide.png --layout elements.json [--grid globe]
    python validate.py post-dir/            # reads post-dir/layout.json
"""

import argparse
import json
from pathlib import Path

from PIL import Image

CANVAS = (1080, 1920)
# Content boxes and zones, from phone screenshots of the caption-panel post view
# (Nov. 1, 2026), centered on canvas y=1014. A post's layout.json carries its
# own and overrides these.
GRIDS = {
    "standard": {
        "safe": (63, 369, 896, 1659),
        "zones": {
            "header": (63, 369, 896, 625),
            "stage": (63, 637, 896, 1470),
            "footer": (63, 1482, 896, 1659),
            "band": (63, 369, 896, 1470),
            "canvas": (0, 0, 1080, 1920),
        },
    },
    # One-line title; the globe stage runs from the left margin to the rail's edge.
    "globe": {
        "safe": (30, 379, 930, 1650),
        "zones": {
            "header": (63, 379, 896, 549),
            "stage": (30, 561, 930, 1461),
            "footer": (63, 1473, 896, 1650),
            "band": (63, 379, 896, 1461),
            "canvas": (0, 0, 1080, 1920),
        },
    },
}
SAFE = GRIDS["standard"]["safe"]
ZONES = GRIDS["standard"]["zones"]
TOLERANCE = 1.0
MIN_STAGE_FILL = 0.5


def inside(box, zone, tolerance=TOLERANCE) -> bool:
    x0, y0, x1, y1 = box
    left, top, right, bottom = zone
    return (
        x0 >= left - tolerance
        and y0 >= top - tolerance
        and x1 <= right + tolerance
        and y1 <= bottom + tolerance
    )


def overlaps(a, b, tolerance=TOLERANCE) -> bool:
    return (
        a[0] < b[2] - tolerance
        and a[2] > b[0] + tolerance
        and a[1] < b[3] - tolerance
        and a[3] > b[1] + tolerance
    )


def box_of(item: dict) -> tuple[float, float, float, float]:
    return (item["x"], item["y"], item["x"] + item["width"], item["y"] + item["height"])


def check_canvas(image_path: Path) -> list[str]:
    with Image.open(image_path) as image:
        if image.size != CANVAS:
            return [f"{image_path.name}: canvas is {image.size}, expected {CANVAS}"]
    return []


def check_elements(label: str, elements: list[dict], safe, zones: dict) -> list[str]:
    errors = []
    essential = [item for item in elements if item.get("essential", True)]
    for item in essential:
        box = box_of(item)
        if not inside(box, safe):
            errors.append(f"{label}: {item['name']} is outside the safe area")
        zone = item.get("zone")
        if zone and zone in zones and not inside(box, zones[zone]):
            errors.append(f"{label}: {item['name']} leaves the {zone}")
    for index, a in enumerate(essential):
        for b in essential[index + 1 :]:
            if a.get("zone") and a.get("zone") == b.get("zone"):
                if overlaps(box_of(a), box_of(b)):
                    errors.append(f"{label}: {a['name']} overlaps {b['name']} in the {a['zone']}")
    return errors


def stage_fill(image_path: Path, stage) -> float:
    """Share of stage pixels that differ from the slide background."""
    with Image.open(image_path) as image:
        rgb = image.convert("RGB")
        background = rgb.getpixel((5, 5))
        crop = rgb.crop(tuple(round(v) for v in stage)).resize((147, 147))
        pixels = [crop.getpixel((x, y)) for x in range(147) for y in range(147)]
    differs = sum(1 for p in pixels if max(abs(p[i] - background[i]) for i in range(3)) > 12)
    return differs / len(pixels)


def validate_image(
    image_path: Path, layout_path: Path | None, grid: str = "standard"
) -> tuple[list[str], list[str]]:
    errors = check_canvas(image_path)
    if layout_path:
        data = json.loads(layout_path.read_text())
        chosen = GRIDS[grid]
        errors += check_elements(
            image_path.name, data.get("elements", []), chosen["safe"], chosen["zones"]
        )
    return errors, []


def validate_post(directory: Path) -> tuple[list[str], list[str]]:
    layout = directory / "layout.json"
    if not layout.exists():
        return [f"No layout.json in {directory}"], []
    document = json.loads(layout.read_text())
    safe = tuple(document.get("safe", SAFE))
    zones = {name: tuple(box) for name, box in document.get("zones", ZONES).items()}
    errors, warnings = [], []
    stages = set()
    for slide in document["slides"]:
        path = directory / slide["file"]
        if not path.exists():
            errors.append(f"{slide['file']}: missing")
            continue
        errors += check_canvas(path)
        errors += check_elements(slide["file"], slide["elements"], safe, zones)
        for item in slide["elements"]:
            if item["name"] == "map":
                box = box_of(item)
                stages.add(tuple(round(v) for v in box))
                fill = stage_fill(path, box)
                if fill < MIN_STAGE_FILL:
                    warnings.append(f"{slide['file']}: map fills {fill:.0%} of the stage")
    if len(stages) > 1:
        errors.append(f"map slides use {len(stages)} different stage rectangles: {sorted(stages)}")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("target", type=Path, help="A PNG, or a post directory with layout.json")
    parser.add_argument("--layout", type=Path, help="Element boxes for a single PNG")
    parser.add_argument(
        "--grid", choices=sorted(GRIDS), default="standard", help="Zones for a single PNG"
    )
    args = parser.parse_args()
    if args.target.is_dir():
        errors, warnings = validate_post(args.target)
    else:
        errors, warnings = validate_image(args.target, args.layout, args.grid)
    for line in warnings:
        print(f"WARN: {line}")
    print("\n".join(errors) if errors else "PASS: canvas, safe area and zones validated")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
