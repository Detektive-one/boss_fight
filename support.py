import pygame
from os import walk
import os

def import_sprite_sheet(path, cols, rows, row_index, frame_count=None):
    """
    Imports a specific row of animation from a sprite sheet.
    path: absolute path to the image
    cols: total columns in the sheet
    rows: total rows in the sheet
    row_index: which row to import (0-indexed)
    frame_count: how many frames to import from that row (starts from left). If None, imports all cols.
    """
    surface = pygame.image.load(path).convert_alpha()
    sheet_width = surface.get_width()
    sheet_height = surface.get_height()
    
    frame_width = sheet_width // cols
    frame_height = sheet_height // rows
    
    animation_frames = []
    
    count = cols if frame_count is None else frame_count
    
    for col in range(count):
        rect = pygame.Rect(col * frame_width, row_index * frame_height, frame_width, frame_height)
        image_surf = pygame.Surface((frame_width, frame_height), pygame.SRCALPHA)
        image_surf.blit(surface, (0, 0), rect)
        
        # Check if empty (optional optimization but good for variable length anims)
        if pygame.mask.from_surface(image_surf).count() > 0:
            animation_frames.append(image_surf)
        
    return animation_frames
