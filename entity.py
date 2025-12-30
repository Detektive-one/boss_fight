import pygame
from math import sin
from settings import *

class Entity(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.frame_index = 0
        self.animation_speed = 0.15
        self.direction = pygame.math.Vector2()
        self.on_ground = False
        self.visual_y_offset = 0 # Offset to sink sprite if needed

    def apply_gravity(self):
        self.direction.y += GRAVITY
        self.rect.y += self.direction.y
        
        # Floor Collision (Simple)
        floor_y = GROUND_Y_POS + self.visual_y_offset
        if self.rect.bottom >= floor_y:
            self.rect.bottom = floor_y
            self.direction.y = 0
            self.on_ground = True
        else:
            self.on_ground = False

    def move(self, speed):
        # Horizontal Movement
        if self.direction.x != 0: # Only normalize if we have input, but for simple platformer just x * speed works differently usually
             # keeping simple movement for now
             pass
             
        self.rect.x += self.direction.x * speed
        
        # Vertical (Gravity)
        self.apply_gravity()

    def wave_value(self):
        value = sin(pygame.time.get_ticks())
        if value >= 0: return 255
        else: return 0
