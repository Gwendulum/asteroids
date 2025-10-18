import pygame
from constants import *
from player import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    clock = pygame.time.Clock()
    dt = 0

    

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)

    inf_num = 1
    while inf_num != 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
           
        
        dt = clock.tick(60) /1000

        screen.fill("black")

        for object in drawable:
            object.draw(screen)

        updatable.update(dt) 

        

        pygame.display.flip()

       
        

        
        
    print("Starting Asteroids!")
    print("Screen width: 1280")
    print("Screen height: 720")


if __name__ == "__main__":
    main()
