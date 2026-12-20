import math
import pygame
import numpy as np


class BlackHole:
    def __init__(self, x, y, z, radius, mass,
                 velocity=None, acceleration=None, spin=None):
        self.x, self.y, self.z = x, y, z
        self.radius = radius  # visual radius, in pixels
        self.mass = mass
        self.velocity = np.array(velocity if velocity is not None else [0, 0, 0])
        self.acceleration = np.array(
            acceleration if acceleration is not None else [0, 0, 0]
        )
        self.spin = np.array(spin if spin is not None else [0, 0, 0])

    def draw(self, screen):
        center = (int(self.x), int(self.y))
        radius = int(self.radius)

        pygame.draw
        pygame.draw.circle(screen, (255, 120, 0), center, radius + 6, 4)
        pygame.draw.circle(screen, (0, 0, 0), center, radius)
        pygame.draw.circle(
            screen, (0, 0, 0), 
            (int(self.x), int(self.y)),
            int(self.radius)
        )
