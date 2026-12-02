import json

def get_json_data(json_path):
    with open(json_path, encoding="utf-8") as f:
        return json.load(f)

def get_key(data: dict, data_name, json_path=""):
    if data_name not in data:
        raise KeyError(f"'{data_name}' missing in {json_path}")
    return data[data_name]