import matplotlib.pyplot as plt
import numpy as np
import pygame
from .Blackhole import BlackHole

pygame.init()
pygame.display.set_caption("Anoname")

black_hole = BlackHole(x=640, y=360, z=0, radius=20, mass=1000)

screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0,0,0))  # Clear the screen with black color

    for x in range(0, 1280, 20):
        for y in range(0, 720, 20):
            # Show each grid sample point
            pygame.draw.circle(screen, (60, 60, 60), (x, y), 1)

            dx = x - black_hole.x
            dy = y - black_hole.y
            distance = np.hypot(dx, dy)

            if distance == 0:
                continue

            # Direction toward the black hole
            direction_x = -dx / distance
            direction_y = -dy / distance

            # Map force to a visible arrow length
            force = black_hole.mass / distance**2
            arrow_length = max(2, min(24, force * 200))

            end_x = round(x + direction_x * arrow_length)
            end_y = round(y + direction_y * arrow_length)

            pygame.draw.line(
                screen,
                (200, 220, 255),
                (x, y),
                (end_x, end_y),
                1,
            )


    black_hole.draw(screen)

    pygame.display.flip()
   


    clock.tick(60)


pygame.quit()