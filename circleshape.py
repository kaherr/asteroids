import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # sub-classes must override
        pass

    def update(self, dt):
        # sub-classes must override
        pass

    def collision(self, another_circle):
        if self.position.distance_to(another_circle.position) <= self.radius + another_circle.radius:
            return True
        else:
            return False



# Model solution after Chapter 2
# import pygame


# Base class for game objects
# class CircleShape(pygame.sprite.Sprite):
#     def __init__(self, x, y, radius):
#         if hasattr(self, "containers"):
#             super().__init__(self.containers)
#         else:
#             super().__init__()
#         self.position = pygame.Vector2(x, y)
#         self.velocity = pygame.Vector2(0, 0)
#         self.radius = radius

#     def draw(self, screen):
#         # must override
#         pass

#     def update(self, dt):
#         # must override
#         pass


# Model solution after Chapter 3:
# import pygame


# Base class for game objects
# class CircleShape(pygame.sprite.Sprite):
#     def __init__(self, x, y, radius):
#         if hasattr(self, "containers"):
#             super().__init__(self.containers)
#         else:
#             super().__init__()
#         self.position = pygame.Vector2(x, y)
#         self.velocity = pygame.Vector2(0, 0)
#         self.radius = radius

#     def draw(self, screen):
#         # must override
#         pass

#     def update(self, dt):
#         # must override
#         pass

#     def collides_with(self, other):
#         return self.position.distance_to(other.position) <= self.radius + other.radius