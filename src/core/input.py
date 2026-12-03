import glfw

def read_input(screen, keys):
    result = {}
    for name, key in keys.items():
        result[name] = glfw.get_key(screen, key) == glfw.PRESS
    return result

def just_pressed(now, before):
    result = {}
    for name in now:
        result[name] = now[name] and not before[name]
    return result