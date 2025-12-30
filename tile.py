import pygame
from settings import *

class Ground(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        
        # Create a textured ground
        self.image = pygame.Surface((WIDTH, 100))
        self.image.fill((50, 50, 50)) # Dark Grey base
        
        # Draw some details (simple grid/bricks)
        for x in range(0, WIDTH, 64):
            pygame.draw.line(self.image, (70, 70, 70), (x, 0), (x, 100), 2)
            pygame.draw.line(self.image, (70, 70, 70), (0, 0), (WIDTH, 0), 4) # Top border
            
        self.rect = self.image.get_rect(topleft=(0, GROUND_Y_POS))
