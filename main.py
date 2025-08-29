import pygame
import sys
from constants import *
from circleshape import *
from player import *
from asteroid import *
from asteroidfield import AsteroidField
from shooting import Shot
import random
def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    


    screen  = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    h= pygame.time.Clock()
    dt = 0
    updatable= pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    Shot.containers = (bullets,drawable,updatable)
    Asteroid.containers = (asteroids, updatable,drawable)
    Player.containers = (updatable,drawable)
    AsteroidField.containers = (updatable)
    play = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    astfield = AsteroidField()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0,0,0))
        for thing in drawable:
            thing.draw(screen)
        updatable.update(dt)
        for ast in asteroids:
            collide = play.collision(ast)
            if collide == True:
                print("Game Over!")
                sys.exit()
            for b in bullets:
                c = b.collision(ast)
                if c == True:
                    b.kill()
                    ast.split()

        pygame.display.flip()
        dt = h.tick(60)/1000





if __name__ == "__main__":
    main()
