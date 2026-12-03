import src.core.config as config

def create_drift(stage_layers):
    return [0.0] * len(stage_layers)

def update(drift, stage_layers):
    for i, texture in enumerate(stage_layers):
        drift[i] = (drift[i] + config.LAYER_DRIFT[i]) % texture[1]
    return drift