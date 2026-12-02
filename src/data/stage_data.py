from pathlib import Path

from src.data import json_loader

ROOT = Path(__file__).resolve().parent.parent.parent


def get_stage_layers(stage_name: str, variant: str) -> list[Path]:
    paths_json = ROOT / "data" / "data_paths" / "paths.json"
    paths = json_loader.get_json_data(paths_json)

    stages = json_loader.get_key(paths, "stages", paths_json)
    stage_rel_path = json_loader.get_key(stages, stage_name, paths_json)

    stage_path = ROOT / stage_rel_path
    data = json_loader.get_json_data(stage_path)

    folder = ROOT / json_loader.get_key(data, "folder", stage_path)
    variants = json_loader.get_key(data, "variants", stage_path)
    layers = json_loader.get_key(variants, variant, stage_path)

    layer_paths = []
    for layer in layers:
        image_path = folder / layer
        if not image_path.exists():
            raise FileNotFoundError(f"layer not found: {image_path}")
        layer_paths.append(image_path)

    return layer_paths


# TEST: python -m src.data.stage_data
if __name__ == "__main__":
    for p in get_stage_layers("ocean_view", "day"):
        print(p)