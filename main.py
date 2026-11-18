import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init() # Initialize pygame
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Main game loop
    running = True
    while running:
        log_state()
        
        # pygame event queue
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return  # Exit the main function to quit the game
        screen.fill("black") # Clear the screen with black color
        pygame.display.flip() # Update the display
    
if __name__ == "__main__":
    main()
