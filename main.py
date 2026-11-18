import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init() # Initialize pygame
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    clock = pygame.time.Clock() # Create a clock to manage the FPS
    dt = 0.0 # Delta time between frames

    # Main game loop
    running = True
    while running:
        log_state()
        
        # pygame event queue
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return  # Exit the main function to quit the game
        
        player.update(dt) # Update the player
        
        screen.fill("black") # Clear the screen with black color
        
        player.draw(screen) # Draw the player
        
        pygame.display.flip() # Update the display
    
        # Cap framerate at 60 FPS and get elapsed time in seconds
        dt = clock.tick(60) / 1000.0 # Update the delta time
        
        
        
if __name__ == "__main__":
    main()
