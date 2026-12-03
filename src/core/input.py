import glfw

def read_input(screen, keys):
    result = {}
    for name, key in keys.items():
        result[name] = glfw.get_key(screen, key) == glfw.PRESS
    return result