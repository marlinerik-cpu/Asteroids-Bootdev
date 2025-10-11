import pygame
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from player import Player

def main():
    pygame.init()
    #print("Starting Asteroids!")
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    clock = pygame.time.Clock() #creates a clock used to control fps
    dt = 0
    while True:
        dt = clock.tick(60)/1000 #sets game to 60 fps
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        player.update(dt)
        screen.fill((0,0,0))
        player.draw(screen)
        pygame.display.flip()
        
        
        
        
if __name__ == "__main__":
    main()
