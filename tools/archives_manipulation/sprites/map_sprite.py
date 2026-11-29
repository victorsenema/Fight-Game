from pathlib import Path

from tools.archives_manipulation import data_manager

ROOT = Path(__file__).resolve().parent.parent.parent.parent


def get_stage_layers(stage_name: str, variant: str) -> list[Path]:
    paths_json = ROOT / "data" / "data_paths" / "paths.json"
    paths = data_manager.get_json_data(paths_json)

    stages = data_manager.get_key(paths, "stages", paths_json)
    stage_rel_path = data_manager.get_key(stages, stage_name, paths_json)

    stage_path = ROOT / stage_rel_path
    data = data_manager.get_json_data(stage_path)

    folder = ROOT / data_manager.get_key(data, "folder", stage_path)
    variants = data_manager.get_key(data, "variants", stage_path)
    layers = data_manager.get_key(variants, variant, stage_path)

    layer_paths = []
    for layer in layers:
        image_path = folder / layer
        if not image_path.exists():
            raise FileNotFoundError(f"layer not found: {image_path}")
        layer_paths.append(image_path)

    return layer_paths


# TEST: python -m tools.archives_manipulation.sprites.map_sprite
if __name__ == "__main__":
    for p in get_stage_layers("ocean_view", "day"):
        print(p)