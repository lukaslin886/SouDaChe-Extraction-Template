import pygame
import sys
from game import Game

def main():
    pygame.init()
    pygame.font.init()
    
    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Escape from Duckov - 逃離鴨科夫")
    
    clock = pygame.time.Clock()
    game = Game(WIDTH, HEIGHT)
    
    running = True
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    if game.game_over or game.escaped:
                        game = Game(WIDTH, HEIGHT)

        # Update
        game.update()
        
        # Draw
        game.draw(screen)
        
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
