import pygame
from random import choice
from settings import *
from entity import Entity
from support import import_sprite_sheet

class Boss(Entity):
    def __init__(self, pos, groups, player):
        super().__init__(groups)
        self.player = player
        self.status = 'idle'
        self.frame_index = 0
        self.animation_speed = 0.15
        
        # Load Assets
        self.animations = {}
        self.import_assets()
        
        # Setup Image
        self.image = self.animations[self.status][self.frame_index]
        self.rect = self.image.get_rect(topleft=pos)
        # Fix floating: Move hitbox logic or just visually offset?
        # Better: Shrink the rect so feet are at bottom
        self.rect = self.rect.inflate(0, -20) # Shrink height by 20 (looks like 10px spacing top/bottom)
        self.hitbox = self.rect.inflate(-40, 0) # Narrow hitbox width
        
        # Stats
        self.speed = 30
        self.health = 500
        self.visual_y_offset = 45 # Sink into ground to fix floating feet
        
        # State Machine Inputs
        self.can_attack = True
        self.attack_cooldown_time = 2000
        self.attack_cooldown_time = 2000
        self.last_attack_time = 0
        self.attack_start_time = 0
        
        # Attack Logic
        self.current_attack = None

    def import_assets(self):
        # Path
        path = r'c:\Users\sarth\OneDrive\Desktop\coding\boss_fight\sprites\WarriorWoman-Sheet.png'
        
        # Config (Grid: 16x25)
        cols = 16
        rows = 25
        
        self.animations = {
            'idle': [],
            'attack_slash_v': [],
            'attack_slash_combo': [],
            'attack_grab': [],
            'attack_kick': [],
            'death': []
        }
        
        # 1st row (index 0) is Idle
        self.animations['idle'] = import_sprite_sheet(path, cols, rows, 0)
        
        # 12th row (index 11) is Vertical Slash
        self.animations['attack_slash_v'] = import_sprite_sheet(path, cols, rows, 11)
        
        # New Movement Animations
        self.animations['run'] = import_sprite_sheet(path, cols, rows, 2) # Row 2
        self.animations['walk'] = import_sprite_sheet(path, cols, rows, 3) # Row 3
        
        # Double Slash: Row 6 (Index 5) + Row 7 (Index 6)
        row6 = import_sprite_sheet(path, cols, rows, 5)
        row7 = import_sprite_sheet(path, cols, rows, 6)
        self.animations['attack_slash_combo_2'] = row6 + row7
        
        # Triple Slash: Row 6 + Row 7 + Row 6
        self.animations['attack_slash_combo_3'] = row6 + row7 + row6
         
        # Thrust (Using Run animation - Row 2)
        # We can re-use the 'run' animation for thrust or load it explicitly
        self.animations['attack_thrust'] = self.animations['run']

        
        # 14th row (index 13) for Grab
        self.animations['attack_grab'] = import_sprite_sheet(path, cols, rows, 13)
        
        # 15th row (index 14) potentially Uppercut (Guessing based on missing description)
        self.animations['attack_uppercut'] = import_sprite_sheet(path, cols, rows, 14)
        
        # 17th row (index 16) for Kick
        self.animations['attack_kick'] = import_sprite_sheet(path, cols, rows, 16)
        
        # 25th row (index 24) for Death
        self.animations['death'] = import_sprite_sheet(path, cols, rows, 24)
        
        # Scale all images
        for key in self.animations:
            new_frames = []
            for img in self.animations[key]:
                s = pygame.transform.scale(img, (int(img.get_width() * BOSS_SCALE), int(img.get_height() * BOSS_SCALE)))
                new_frames.append(s)
            self.animations[key] = new_frames

    def get_status(self):
        # Distance to player
        # In a platformer, Y distance matters less for triggering horizontal attacks, 
        # but we should check if player is vaguely on same level or close.
        # For now, just use X distance primarily.
        distance_x = abs(self.player.rect.centerx - self.rect.centerx)
        distance_y = abs(self.player.rect.centery - self.rect.centery)
        
    def get_status(self):
        # Distance to player
        distance_x = abs(self.player.rect.centerx - self.rect.centerx)
        
        if self.status in ['attack_slash_v', 'attack_slash_combo_2', 'attack_slash_combo_3', 'attack_grab', 'attack_kick', 'attack_thrust', 'attack_uppercut']:
            # Normal End Condition (Animation Finish)
            if self.status != 'attack_thrust':
                if self.frame_index >= len(self.animations[self.status]) - 1:
                    self.status = 'idle'
                    self.can_attack = False
                    self.last_attack_time = pygame.time.get_ticks()
            
            # Thrust Logic (Time/Distance based)
            if self.status == 'attack_thrust':
                direction = 1 if self.player.rect.centerx > self.rect.centerx else -1
                self.rect.x += direction * 20 # Speed
                
                # Loop Animation
                if self.frame_index >= len(self.animations[self.status]) - 1:
                    self.frame_index = 0
                
                # End condition: 1 second duration or off-screen
                if pygame.time.get_ticks() - self.attack_start_time > 1000:
                    self.status = 'idle'
                    self.can_attack = False
                    self.last_attack_time = pygame.time.get_ticks()
                
                if self.rect.right < 0 or self.rect.left > WIDTH:
                    self.status = 'idle'
                    self.can_attack = False
                    self.last_attack_time = pygame.time.get_ticks()
            
            # Uppercut Movement (Jump)
            if self.status == 'attack_uppercut':
                # Simple arc
                progress = self.frame_index / len(self.animations[self.status])
                if progress < 0.5:
                    self.rect.y -= 4
                else:
                    self.rect.y += 4
                
        else:
            # AI Logic (Idle / Move)
            if self.can_attack:
                # Decide Action based on range
                if distance_x < 150:
                    # Close Range: Attack
                    attacks = ['attack_kick', 'attack_slash_combo_2', 'attack_slash_combo_3', 'attack_uppercut']
                    self.status = choice(attacks)
                    self.frame_index = 0
                    self.attack_start_time = pygame.time.get_ticks()
                
                elif distance_x < 400:
                    # Mid Range: Chase or Closing Attack
                    # 30% chance to attack, 70% chance to chase
                    if choice([True, False, False]): 
                        attacks = ['attack_slash_v', 'attack_grab']
                        self.status = choice(attacks)
                        self.frame_index = 0
                        self.attack_start_time = pygame.time.get_ticks()
                    else:
                        self.status = 'run'
                        
                else:
                    # Long Range: Chase or Thrust
                    if choice([True, False, False]): # Low chance to thrust immediately
                         self.status = 'attack_thrust'
                         self.frame_index = 0
                         self.attack_start_time = pygame.time.get_ticks()
                    else:
                        self.status = 'run'
            else:
                 # Cooldown / Passive State
                 self.status = 'walk' # Move slowly ? or idle
                 # Actually, let's make her walk towards player slowly while cooling down?
                 # Or just idle. Let's do Walk for better feel.
                 self.status = 'walk'

            # Movement Logic for Non-Attack States
            if self.status == 'run':
                direction = 1 if self.player.rect.centerx > self.rect.centerx else -1
                self.rect.x += direction * 18 # Increased Run speed (was 5)
                
            if self.status == 'walk':
                direction = 1 if self.player.rect.centerx > self.rect.centerx else -1
                # Only walk if far enough?
                if distance_x > 100:
                    self.rect.x += direction * 9 # Walk speed
                else:
                    self.status = 'idle'

    def cooldowns(self):
        current_time = pygame.time.get_ticks()
        if not self.can_attack:
            if current_time - self.last_attack_time >= self.attack_cooldown_time:
                self.can_attack = True

    def animate(self):
        animation = self.animations[self.status]
        
        self.frame_index += self.animation_speed
        if self.frame_index >= len(animation):
            if self.status == 'death':
                self.frame_index = len(animation) - 1
            else:
                self.frame_index = 0
                
        # Basic Flip Logic
        image = animation[int(self.frame_index)]
        if self.player.rect.centerx < self.rect.centerx:
            self.image = pygame.transform.flip(image, True, False)
        else:
            self.image = image
            
        # Re-calc rect but keep bottom position (Ground anchor)
        old_bottom = self.rect.bottom
        self.rect = self.image.get_rect(center = self.rect.center)
        # Apply floating fix again if needed, or just anchor bottom
        self.rect.bottom = old_bottom

    def update(self):
        self.cooldowns()
        self.get_status()
        self.animate()
        
        # Physics / Gravity
        # Don't apply gravity during Uppercut as it controls Y manually for now
        if self.status != 'attack_uppercut':
            self.apply_gravity()
        
        # Update Hitbox
        self.hitbox.center = self.rect.center
