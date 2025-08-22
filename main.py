import pygame
from constants import *
from circleshape import *
from player import *
def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    play = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)


    screen  = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    h= pygame.time.Clock()
    dt = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0,0,0))
        play.draw(screen)
        play.update(dt)
        pygame.display.flip()
        dt = h.tick(60)/1000





if __name__ == "__main__":
    main()
