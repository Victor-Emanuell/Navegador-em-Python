import pygame
import sys 

pygame.init()

LARGURA, ALTURA = 800, 600 
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Pong")

PRETO = (0,0,0)
BRANCO = (255, 255, 255)

clock = pygame.time.Clock()
FPS = 60

tela.fill(PRETO)

pygame.quit()