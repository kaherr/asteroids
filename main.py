from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import pygame
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field_obj = AsteroidField()
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        # player.update(dt)

        for item in updatable:
            item.update(dt)

        # checking for collision with player
        for asteroid in asteroids:
            has_collided = asteroid.collision(player)
            if has_collided:
                print("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for bullet in shots:
                has_collided = asteroid.collision(bullet)
                if has_collided:
                    bullet.kill()
                    asteroid.split()


        screen.fill((0,0,0))
        # player.draw(screen)

        for item in drawable:
            item.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000
    # print("Starting Asteroids!")
    # print(f"Screen width: {SCREEN_WIDTH}")
    # print(f"Screen height: {SCREEN_HEIGHT}")



if __name__ == "__main__":
    main()


# Model solution after Chapter 2:
# def main():
#     pygame.init()
#     screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
#     clock = pygame.time.Clock()

#     updatable = pygame.sprite.Group()
#     drawable = pygame.sprite.Group()

#     Player.containers = (updatable, drawable)

#     player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

#     dt = 0

#     while True:
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 return

#         updatable.update(dt)

#         screen.fill("black")

#         for obj in drawable:
#             obj.draw(screen)

#         pygame.display.flip()

#         # limit the framerate to 60 FPS
#         dt = clock.tick(60) / 1000


# if __name__ == "__main__":
#     main()


# Model solution after chapter 3:
# import sys
# import pygame
# from constants import *
# from player import Player
# from asteroid import Asteroid
# from asteroidfield import AsteroidField
# from shot import Shot


# def main():
#     pygame.init()
#     screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
#     clock = pygame.time.Clock()

#     updatable = pygame.sprite.Group()
#     drawable = pygame.sprite.Group()
#     asteroids = pygame.sprite.Group()
#     shots = pygame.sprite.Group()

#     Asteroid.containers = (asteroids, updatable, drawable)
#     Shot.containers = (shots, updatable, drawable)
#     AsteroidField.containers = updatable
#     asteroid_field = AsteroidField()

#     Player.containers = (updatable, drawable)

#     player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

#     dt = 0

#     while True:
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 return

#         updatable.update(dt)

#         for asteroid in asteroids:
#             if asteroid.collides_with(player):
#                 print("Game over!")
#                 sys.exit()

#             for shot in shots:
#                 if asteroid.collides_with(shot):
#                     shot.kill()
#                     asteroid.split()

#         screen.fill("black")

#         for obj in drawable:
#             obj.draw(screen)

#         pygame.display.flip()

#         # limit the framerate to 60 FPS
#         dt = clock.tick(60) / 1000


# if __name__ == "__main__":
#     main()