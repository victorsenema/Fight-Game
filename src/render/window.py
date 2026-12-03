import glfw
from OpenGL.GL import *
import src.core.config as config

def create_window(width, height):
    if not glfw.init():
       return None
    glfw.window_hint(glfw.RESIZABLE, False)
    window = glfw.create_window( width, height, "Fight Game", None, None )

    if not window:
        glfw.terminate()
        return None
    
    glfw.make_context_current(window)
    glfw.swap_interval(0) # Turn off Vsync
    return window

def setup_screen(window):
    glPointSize(config.SCALE) # use the scale for each pixel

    W, H = glfw.get_framebuffer_size(window)
    glViewport(0,0, W, H)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, config.GAME_W, 0.0, config.GAME_H, -1.0, 1.0)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA) 