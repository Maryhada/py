import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen size
WIDTH = 800
HEIGHT = 600

# Create the game screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Set the window title
pygame.display.set_caption("My First Pygame Screen")

# Background colour (Sky Blue)
BACKGROUND = (135, 206, 235)

# Main game loop
running = True
while running:
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the screen with the background colour
    screen.fill(BACKGROUND)

    # Update the display
    pygame.display.flip()

# Quit Pygame
pygame.quit()
sys.exit()