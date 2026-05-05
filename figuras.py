import glfw
from OpenGL.GL import *

def init():
    if not glfw.init():
        return False
    return True

def create_window():
    window = glfw.create_window(800, 600, "Figuras 2D", None, None)
    if not window:
        glfw.terminate()
        return None
    glfw.make_context_current(window)
    return window

def setup():
    # Define o sistema de coordenadas (espaço 2D)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, 800, 0, 600, -1, 1)  # Coordenadas: (0,0) canto inferior esquerdo
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

def draw_triangle():
    glBegin(GL_TRIANGLES)
    glColor3f(1.0, 0.0, 0.0)  # Vermelho
    glVertex2f(100, 100)
    glVertex2f(200, 100)
    glVertex2f(150, 200)
    glEnd()

def draw_rectangle():
    glBegin(GL_QUADS)
    glColor3f(0.0, 1.0, 0.0)  # Verde
    glVertex2f(300, 100)
    glVertex2f(500, 100)
    glVertex2f(500, 250)
    glVertex2f(300, 250)
    glEnd()

def draw_circle(cx, cy, radius, segments=50):
    import math
    glBegin(GL_TRIANGLE_FAN)
    glColor3f(0.0, 0.0, 1.0)  # Azul
    glVertex2f(cx, cy)  # Centro
    for i in range(segments + 1):
        angle = 2 * math.pi * i / segments
        x = cx + radius * math.cos(angle)
        y = cy + radius * math.sin(angle)
        glVertex2f(x, y)
    glEnd()

def draw_line():
    glLineWidth(3.0)
    glBegin(GL_LINES)
    glColor3f(1.0, 1.0, 0.0)  # Amarelo
    glVertex2f(50, 400)
    glVertex2f(750, 400)
    glEnd()

def draw_polygon():
    import math
    cx, cy, radius, sides = 650, 150, 80, 6  # Hexágono
    glBegin(GL_POLYGON)
    glColor3f(1.0, 0.5, 0.0)  # Laranja
    for i in range(sides):
        angle = 2 * math.pi * i / sides
        glVertex2f(cx + radius * math.cos(angle), cy + radius * math.sin(angle))
    glEnd()

def display():
    glClearColor(0.1, 0.1, 0.1, 1.0)  # Fundo cinza escuro
    glClear(GL_COLOR_BUFFER_BIT)

    draw_triangle()
    draw_rectangle()
    draw_circle(200, 450, 80)
    draw_line()
    draw_polygon()

    glfw.swap_buffers(window)

def main():
    if not init():
        return
    global window
    window = create_window()
    if not window:
        return
    setup()
    while not glfw.window_should_close(window):
        display()
        glfw.poll_events()
    glfw.terminate()

if __name__ == "__main__":
    main()