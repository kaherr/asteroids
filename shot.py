from circleshape import CircleShape
from constants import *
import pygame

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

# Model solution after Chapter 3:
# import pygame
# from constants import *
# from circleshape import CircleShape


# class Shot(CircleShape):
#     def __init__(self, x, y):
#         super().__init__(x, y, SHOT_RADIUS)

#     def draw(self, screen):
#         pygame.draw.circle(screen, "white", self.position, self.radius, 2)

#     def update(self, dt):
#         self.position += self.velocity * dt