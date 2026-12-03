from pathlib import Path

from src.data import json_loader

ROOT = Path(__file__).resolve().parent.parent.parent


def load_fighter_data(fighter_name: str) -> dict:
    paths_json = ROOT / "data" / "data_paths" / "paths.json"
    paths = json_loader.get_json_data(paths_json)

    characters = json_loader.get_key(paths, "characters", paths_json)
    fighter_rel_path = json_loader.get_key(characters, fighter_name, paths_json)

    fighter_path = ROOT / fighter_rel_path
    data = json_loader.get_json_data(fighter_path)

    folder = ROOT / json_loader.get_key(data, "folder", fighter_path)
    sprites = json_loader.get_key(data, "sprites", fighter_path)
    frames = json_loader.get_key(data, "sprites_frames_quantity", fighter_path)

    animations = {}
    for anim_name, file_name in sprites.items():
        image_path = folder / file_name
        if not image_path.exists():
            raise FileNotFoundError(f"sprite not found: {image_path}")

        animations[anim_name] = {
            "path": image_path,
            "frames": json_loader.get_key(frames, anim_name, fighter_path),
        }

    return animations


# TEST: python -m src.data.fighter_data
if __name__ == "__main__":
    for name in ["martial_hero", "martial_hero_2"]:
        print(name)
        for anim_name, info in load_fighter_data(name).items():
            print("  ", anim_name, info["frames"], info["path"].name)