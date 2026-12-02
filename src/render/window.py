import glfw
from OpenGL.GL import *

def create_window(width, height):
    if not glfw.init():
       return None
    window = glfw.create_window( width, height, "Fight Game", None, None )

    if not window:
        glfw.terminate()
        return None
    
    glfw.make_context_current(window)
    return window
