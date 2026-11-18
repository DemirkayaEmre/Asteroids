import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init() # Initialize pygame
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group() # Create a group for updatable sprites
    drawable = pygame.sprite.Group() # Create a group for drawable sprites
    asteroids = pygame.sprite.Group() # Create a group for asteroids
    shots = pygame.sprite.Group() # Create a group for shots

    Player.containers = (updatable, drawable) # Set the containers for the Player class
    Asteroid.containers = (asteroids, updatable, drawable) # Set the containers for the Asteroid class
    AsteroidField.containers = (updatable) # Set the containers for the AsteroidField class
    Shot.containers = (shots, updatable, drawable) # Set the containers for the Shot class
    
    
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    AsteroidField()
    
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
        
        updatable.update(dt) # Update all updatable sprites
        
        for asteroid in asteroids:
            # Check for collisions between asteroids and the player
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()  # Exit the game if the player is hit by an asteroid
        
        for shot in shots:
            for asteroid in asteroids:
                # Check for collisions between shots and asteroids
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()  # Remove the shot from the game
                    asteroid.split()  # Split the asteroid into smaller pieces
                    # asteroid.kill()  # Remove the asteroid from the game
                    
        
        screen.fill("black") # Clear the screen with black color
        
        for sprite in drawable:
            sprite.draw(screen) # Draw all drawable sprites
        
        pygame.display.flip() # Update the display
    
        # Cap framerate at 60 FPS and get elapsed time in seconds
        dt = clock.tick(60) / 1000.0 # Update the delta time
        
        
        
if __name__ == "__main__":
    main()
