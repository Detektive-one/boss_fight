import pygame
import sys
from settings import *
from debug import debug
from player import Player
from boss import Boss
from ui import UI
from tile import Ground

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Malenia 2D Boss Fight')
        self.clock = pygame.time.Clock()
        
        # Groups
        self.visible_sprites = pygame.sprite.Group()
        self.obstacle_sprites = pygame.sprite.Group() # For floor/walls if any
        
        # Setup
        self.ui = UI()
        self.setup_world()

    def setup_world(self):
        # Create Ground
        Ground([self.visible_sprites, self.obstacle_sprites])

        # Create Player
        self.player = Player((200, HEIGHT // 2), [self.visible_sprites])
        
        # Create Boss
        self.boss = Boss((WIDTH - 200, HEIGHT // 2), [self.visible_sprites], self.player)

    def check_collisions(self):
        if self.boss.status != 'idle' and self.boss.can_attack == False:
            if self.player.hitbox.colliderect(self.boss.hitbox):
                if not self.player.dashing and not self.player.invulnerable:
                    # Special Grab Logic
                    if self.boss.status == 'attack_grab':
                        # Trigger Impale Animation/State on Boss
                        # For now, massive damage + knockback
                        self.player.get_damage(30)
                    else:
                        # Normal Hit
                        self.player.get_damage(10)
                        
                    # Knockback
                    if self.player.rect.centerx < self.boss.rect.centerx:
                        self.player.rect.x -= 20
                    else:
                        self.player.rect.x += 20

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            self.screen.fill(BLACK)
            
            # Logic
            self.visible_sprites.update()
            self.check_collisions()
            
            # Draw
            self.visible_sprites.draw(self.screen)
            self.ui.display(self.player, self.boss)
            
            debug(f"Boss Status: {self.boss.status}")
            
            pygame.display.update()
            self.clock.tick(FPS)

if __name__ == '__main__':
    game = Game()
    game.run()
