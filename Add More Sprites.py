import pygame
import random

# Initialize Pygame
pygame.init()

# Setup Display
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Multiple Sprites Example")

# Define Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Create a Sprite Class
class MySprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        
        # Create the sprite's image and fill it with color
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        
        # Fetch the rectangle that has the dimensions of the image
        self.rect = self.image.get_rect()

# Create a group to hold all sprites
all_sprites = pygame.sprite.Group()

# Generate 10 sprites at random positions
for i in range(10):
    # Create the sprite
    sprite_color = random.choice([RED, BLUE])
    sprite = MySprite(sprite_color, 40, 40)
    
    # Set random coordinates for the sprite
    sprite.rect.x = random.randrange(0, SCREEN_WIDTH - 40)
    sprite.rect.y = random.randrange(0, SCREEN_HEIGHT - 40)
    
    # Add sprite to the group
    all_sprites.add(sprite)

# --- Game Loop ---
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Drawing
    screen.fill(WHITE)
    
    # Draw all sprites in the group
    all_sprites.draw(screen)

    # Update Display
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
