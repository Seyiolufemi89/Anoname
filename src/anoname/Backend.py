import matplotlib.pyplot as plt
import numpy as np
import pygame
from Blackhole import BlackHole

pygame.init()
pygame.display.set_caption("Anoname")




screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    pygame.display.flip()
   


    clock.tick(60)


pygame.quit()