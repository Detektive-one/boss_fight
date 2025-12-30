import pygame
from settings import *
from entity import Entity

class Player(Entity):
    def __init__(self, pos, groups):
        super().__init__(groups)
        self.image = pygame.Surface((32, 64))
        self.image.fill(GREEN)
        self.rect = self.image.get_rect(topleft=pos)
        self.hitbox = self.rect.inflate(0, -10)
        
        # Stats
        self.speed = 5
        self.health = 100
        
        # Dash
        self.dashing = False
        self.dash_time = 0
        self.dash_cooldown = 1000
        self.dash_speed = 15
        self.dash_length = 200
        
        # Invulnerability
        self.invulnerable = False
        self.hurt_time = 0
        self.invulnerability_duration = 500

    def input(self):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_RIGHT]:
            self.direction.x = 1
        elif keys[pygame.K_LEFT]:
            self.direction.x = -1
        else:
            self.direction.x = 0
            
        # Jump
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP]) and self.on_ground:
            self.direction.y = JUMP_SPEED
            self.on_ground = False
            
        # Dash (Shift)
        if keys[pygame.K_LSHIFT] and not self.dashing:
            self.dashing = True
            self.dash_time = pygame.time.get_ticks()
            # Dash in facing direction or movement direction
            if self.direction.x == 0:
                 # Default dash right if not moving ?? Or maybe just don't dash? 
                 # Let's say default right for now or last facind direction (not tracked yet)
                 pass
            
            # Normalize isn't relevant for 1D horizontal dash as much, 
            # but we want to force velocity
            pass

    def cooldowns(self):
        current_time = pygame.time.get_ticks()
        
        if self.dashing:
            if current_time - self.dash_time >= self.dash_length:
                self.dashing = False
        
        if self.invulnerable:
            if current_time - self.hurt_time >= self.invulnerability_duration:
                self.invulnerable = False

    def get_damage(self, amount):
        if not self.invulnerable:
            self.health -= amount
            self.invulnerable = True
            self.hurt_time = pygame.time.get_ticks()
                
    def move(self, speed):
        if self.dashing:
            # If moving, boost speed, else dash forward (need facing direction logic eventually)
            # For now, just boost update speed if x is moving, or boost right if idle (simple)
            if self.direction.x == 0:
                 self.rect.x += self.dash_speed # Dash Right default
            else:
                 self.rect.x += self.direction.x * (self.dash_speed - speed) # Add bonus
                 
        super().move(speed)

    def update(self):
        self.input()
        self.cooldowns()
        self.move(self.speed)
        
        # Flicker if invulnerable
        if self.invulnerable:
            alpha = self.wave_value()
            self.image.set_alpha(alpha)
        else:
            self.image.set_alpha(255)
            
        self.hitbox.center = self.rect.center
