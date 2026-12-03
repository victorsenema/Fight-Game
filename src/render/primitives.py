import src.core.config as config
from OpenGL.GL import *
import numpy as np

def get_color_ramp_step(start_color, end_color, size):
    return (end_color - start_color)/size

def drawQuad(texture, x0, y0, xf, yf, u0, u1):
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, texture[0])

    glBegin(GL_QUADS)

    glTexCoord2f(u0, 0)
    glVertex2f(x0, y0)

    glTexCoord2f(u1, 0)
    glVertex2f(xf, y0)

    glTexCoord2f(u1, 1)
    glVertex2f(xf, yf)

    glTexCoord2f(u0, 1)
    glVertex2f(x0, yf)

    glEnd()
    
    glDisable(GL_TEXTURE_2D)


def draw_rect(x0, y0, xf, yf, start_color, end_color):
    glDisable(GL_TEXTURE_2D)
    glBegin(GL_POINTS)
    
    start_color = np.array((start_color), dtype=float)/255
    end_color = np.array((end_color), dtype=float)/255
    current_color = start_color

    color_step = get_color_ramp_step (start_color, end_color, xf - x0)

    for i in range(x0, xf):
        glColor3f(current_color[0], current_color[1], current_color[2])
        for j in range(y0, yf):
            glVertex2f(i + 0.5, j + 0.5)
        current_color += color_step
    glEnd()
    glColor3f(1, 1, 1) # Reset to White