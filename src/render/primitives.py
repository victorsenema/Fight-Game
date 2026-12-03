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
    if xf <= x0 or yf <= y0:
        return 

    glDisable(GL_TEXTURE_2D)
    glBegin(GL_POINTS)

    start_color = np.array((start_color), dtype=float)/255
    end_color = np.array((end_color), dtype=float)/255
    current_color = start_color

    color_step = get_color_ramp_step(start_color, end_color, xf - x0)

    for i in range(x0, xf):
        glColor3f(current_color[0], current_color[1], current_color[2])
        for j in range(y0, yf):
            glVertex2f(i + 0.5, j + 0.5)
        current_color += color_step
    glEnd()
    glColor3f(1, 1, 1) # Reset to White

def draw_box_outline(box, color):
    left = int(box[0])
    bottom = int(box[1])
    right = int(box[2])
    top = int(box[3])
    if right <= left or top <= bottom:
        return

    glDisable(GL_TEXTURE_2D)
    color = np.array(color, dtype=float) / 255
    glColor3f(color[0], color[1], color[2])

    glBegin(GL_POINTS)
    for x in range(left, right):
        glVertex2f(x + 0.5, bottom + 0.5)
        glVertex2f(x + 0.5, top - 1 + 0.5)
    for y in range(bottom, top):
        glVertex2f(left + 0.5, y + 0.5)
        glVertex2f(right - 1 + 0.5, y + 0.5)
    glEnd()
    glColor3f(1, 1, 1)