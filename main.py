import pygame, constants, player
from logger import log_state


def main():
    pygame.init()
    player_sprite = player.Player((constants.SCREEN_WIDTH / 2),(constants.SCREEN_HEIGHT / 2))
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    while True:
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
                
        screen.fill("black")
        player_sprite.draw(screen)
        player_sprite.update(dt)
        pygame.display.flip()

        dt = (clock.tick(60))/1000
        
    
    
    



if __name__ == "__main__":
    main()
