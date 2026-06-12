import pygame
from ..settings import *

class Button:
    def __init__(self, text, center_pos, font, action, bg_color=(0, 0, 0, 150), hover_color=(50, 50, 50, 200)):
        self.text = text
        self.font = font
        self.center_pos = center_pos
        self.action = action
        
        # Colors
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.text_color = NEON_CYAN
        self.hover_text_color = WHITE
        
        # State
        self.is_hovered = False
        
        # Render initial text
        self.render_text()
        
    def render_text(self):
        color = self.hover_text_color if self.is_hovered else self.text_color
        self.text_surf = self.font.render(self.text, True, color)
        self.text_rect = self.text_surf.get_rect(center=self.center_pos)
        
        # Button Background Rect (Padding)
        self.bg_rect = self.text_rect.inflate(40, 20)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            is_inside = self.bg_rect.collidepoint(event.pos)
            if is_inside != self.is_hovered:
                self.is_hovered = is_inside
                self.render_text() # Update color
                
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.is_hovered and self.action:
                self.action()

    def draw(self, surface):
        # Draw Background (Semi-transparent)
        # Check if surface supports alpha
        s = pygame.Surface((self.bg_rect.width, self.bg_rect.height), pygame.SRCALPHA)
        color = self.hover_color if self.is_hovered else self.bg_color
        s.fill(color)
        
        # Optional: Border for "Tech" look
        if self.is_hovered:
            pygame.draw.rect(s, NEON_MAGENTA, s.get_rect(), 2)
            
        surface.blit(s, self.bg_rect.topleft)
        surface.blit(self.text_surf, self.text_rect)
