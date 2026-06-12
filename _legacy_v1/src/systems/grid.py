import pygame
from ..settings import *

class Grid:
    def __init__(self, map_layout):
        self.map_layout = map_layout
        self.rows = len(map_layout)
        self.cols = len(map_layout[0])
        self.tile_width = 64
        self.tile_height = 32
        
        # Center the grid on screen
        self.offset_x = SCREEN_WIDTH // 2
        self.offset_y = 100

    def cart_to_iso(self, col, row):
        # Convert grid coordinates to isometric screen coordinates
        iso_x = (col - row) * (self.tile_width // 2) + self.offset_x
        iso_y = (col + row) * (self.tile_height // 2) + self.offset_y
        return (iso_x, iso_y)

    def iso_to_cart(self, x, y):
        # Convert screen coordinates to grid coordinates
        # Reverse the math of cart_to_iso
        
        # Adjust for offset
        adj_x = x - self.offset_x
        adj_y = y - self.offset_y
        
        # Solve for col, row
        # iso_y / (h/2) = col + row
        # iso_x / (w/2) = col - row
        
        rise = adj_y / (self.tile_height / 2)
        run = adj_x / (self.tile_width / 2)
        
        col = (rise + run) / 2
        row = (rise - run) / 2
        
        return int(col), int(row)

    def draw(self, surface):
        for row in range(self.rows):
            for col in range(self.cols):
                tile_type = self.map_layout[row][col]
                point = self.cart_to_iso(col, row)
                
                # Draw Diamond
                points = [
                    point,
                    (point[0] + self.tile_width // 2, point[1] + self.tile_height // 2),
                    (point[0], point[1] + self.tile_height),
                    (point[0] - self.tile_width // 2, point[1] + self.tile_height // 2)
                ]
                
                color = (50, 50, 50) # Default Grid Line
                if tile_type == 0: color = (100, 100, 100) # Road is brighter
                if tile_type == 4: color = GREEN # Start
                if tile_type == 3: color = RED # End
                
                pygame.draw.polygon(surface, color, points, 1)

    def is_valid(self, col, row):
        return 0 <= col < self.cols and 0 <= row < self.rows

    def is_buildable(self, col, row):
        if not self.is_valid(col, row): return False
        return self.map_layout[row][col] == 1 # Grass only

    def get_cell_at_mouse(self):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        # Offset the mouse slightly to account for tile center vs top-left
        # Better: use the iso_to_cart function directly on mouse coords
        # Since iso_to_cart reverses cart_to_iso, pass mouse coords
        
        # Adjust y slightly because mouse usually clicks 'top' of tile but logic assumes center/bottom
        # This is a heuristic/tuning value
        adj_mouse_y = mouse_y + 16 
        
        return self.iso_to_cart(mouse_x, adj_mouse_y)
