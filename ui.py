import pygame
from settings import *

class UI:
    def __init__(self):
        
        # General
        self.display_surface = pygame.display.get_surface()
        self.font = pygame.font.Font(None, 24)
        
        # Bar Setup
        self.health_bar_rect = pygame.Rect(10, 10, 200, 20)
        self.boss_bar_rect = pygame.Rect(10, HEIGHT - 40, WIDTH - 20, 30)

    def show_bar(self, current, max_amount, bg_rect, color, name=""):
        # Draw Background
        pygame.draw.rect(self.display_surface, GRAY, bg_rect)
        
        # Converting stat to pixel
        ratio = current / max_amount
        current_width = bg_rect.width * ratio
        current_rect = bg_rect.copy()
        current_rect.width = current_width
        
        # Drawing Bar
        pygame.draw.rect(self.display_surface, color, current_rect)
        pygame.draw.rect(self.display_surface, WHITE, bg_rect, 3) # Border
        
        if name:
            text_surf = self.font.render(name, True, WHITE)
            text_rect = text_surf.get_rect(midleft=(bg_rect.left + 5, bg_rect.centery))
            self.display_surface.blit(text_surf, text_rect)

    def display(self, player, boss):
        self.show_bar(player.health, 100, self.health_bar_rect, GREEN, "Player")
        self.show_bar(boss.health, 500, self.boss_bar_rect, RED, "Malenia 2D")
