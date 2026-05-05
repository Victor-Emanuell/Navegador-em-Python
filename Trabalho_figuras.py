import cairo
import numpy as np
from PIL import Image

def criaImagemVetorial():
    v = cairo.SVGSurface("cgpi1.svg", 201, 201)
    context = cairo.Context(v)
    context.scale(201, 201)

    context.set_source_rgb(0, 0, 0)
    context.set_line_width(0.02)
    context.move_to(0.2, 0.3)
    context.line_to(0.8, 0.7)
    context.stroke()

    context.set_source_rgb(0.3, 0.3, 0.3)
    context.move_to(0.8, 0.3)
    context.line_to(0.2, 0.7)
    context.stroke()

    context.set_source_rgb(0.9, 0.9, 0.9)
    context.arc(0.5, 0.5, 0.3, 0, 2 * 3.14159)
    context.stroke()
    
    return v

def desenhaCirculo(f, c, r, g):
    xc, yc = c
    for x in range(f.shape[1]):
        for y in range(f.shape[0]):
            distancia = ((x - xc)**2 + (y - yc)**2)**0.5
            if abs(distancia - r) < 1:
                f[y, x] = g

def desenhaReta(f, p, q, g):
    x1, y1 = p
    x2, y2 = q
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    passos = max(dx, dy)
    
    if passos == 0:
        return
        
    x_inc = (x2 - x1) / passos
    y_inc = (y2 - y1) / passos
    
    curr_x = x1
    curr_y = y1
    
    for _ in range(int(passos) + 1):
        if 0 <= int(curr_x) < 201 and 0 <= int(curr_y) < 201:
            f[int(curr_y), int(curr_x)] = g
        curr_x += x_inc
        curr_y += y_inc

def passo1():
    v = criaImagemVetorial()
    v.write_to_png("cgpi1.png")

def passo2():
    f = np.full((201, 201), 255, dtype=np.uint8)
    desenhaCirculo(f, (100, 100), 60, 230)
    Image.fromarray(f).save("cgpi2.png")

def passo3():
    f = np.full((201, 201), 255, dtype=np.uint8)
    
    desenhaReta(f, (round(0.2*201), round(0.3*201)), (round(0.8*201), round(0.7*201)), 0)
    desenhaReta(f, (round(0.8*201), round(0.3*201)), (round(0.2*201), round(0.7*201)), 80)
    desenhaCirculo(f, (round(0.5*201), round(0.5*201)), round(0.3*201), 230)
    
    Image.fromarray(f).save("cgpi3.png")

if __name__ == "__main__":
    print('Início da Prática')
    passo1()
    passo2()
    passo3()