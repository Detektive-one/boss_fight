import pygame
import sys
from settings import *
from support import import_sprite_sheet

# Setup
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Animation Viewer')
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Asset Loading
path = r'c:\Users\sarth\OneDrive\Desktop\coding\boss_fight\sprites\WarriorWoman-Sheet.png'
cols = 16
rows = 25

# Load all rows as separate animations to inspect
all_animations = []
for row in range(rows):
    try:
        frames = import_sprite_sheet(path, cols, rows, row)
        # Scale for better visibility
        scaled_frames = []
        for img in frames:
            s = pygame.transform.scale(img, (img.get_width() * 4, img.get_height() * 4)) # 4x Scale
            scaled_frames.append(s)
        all_animations.append(scaled_frames)
    except Exception as e:
        print(f"Error loading row {row}: {e}")

# State
current_row = 0
frame_index = 0
animation_speed = 0.15

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                current_row = (current_row + 1) % len(all_animations)
                frame_index = 0
            elif event.key == pygame.K_LEFT:
                current_row = (current_row - 1) % len(all_animations)
                frame_index = 0

    screen.fill(BLACK)

    # Update Animation
    current_anim = all_animations[current_row]
    frame_index += animation_speed
    if frame_index >= len(current_anim):
        frame_index = 0
    
    image = current_anim[int(frame_index)]
    rect = image.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    
    # Draw
    screen.blit(image, rect)
    
    # Info
    text_surf = font.render(f"Row Index: {current_row} (Use Left/Right Arrows)", True, WHITE)
    screen.blit(text_surf, (10, 10))
    
    # Frame Info
    frame_text = font.render(f"Frame: {int(frame_index)} / {len(current_anim)}", True, WHITE)
    screen.blit(frame_text, (10, 50))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
