import glfw
from OpenGL.GL import *
import core.config as config

def create_window(width, height):
    if not glfw.init():
       return None
    window = glfw.create_window( width, height, "Fight Game", None, None )

    if not window:
        glfw.terminate()
        return None
    
    glfw.make_context_current(window)
    glfw.swap_interval(0) # Turn off Vsync
    return window

def setup_screen(window):
    W, H = glfw.get_framebuffer_size()
    glViewport(0,0, W, H)
