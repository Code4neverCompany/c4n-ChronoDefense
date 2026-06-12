import pygame
from ..settings import *

class RenderSystem:
    def __init__(self, game):
        self.game = game
        self.font = pygame.font.Font(None, 40)
        self.small_font = pygame.font.Font(None, 30)
        
        # HUD Panels
        self.hud_panel = pygame.Surface((450, 100), pygame.SRCALPHA)
        self.hud_panel.fill((0, 0, 0, 180)) # Darker, wider
        pygame.draw.rect(self.hud_panel, NEON_CYAN, self.hud_panel.get_rect(), 2) # Tech border

    def draw(self, surface, state):
        # 1. Clear Screen
        surface.fill(BLACK)
        
        # 2. Draw Map/Grid
        state.grid.draw(surface)
        
        # 3. Draw All Sprites (Sorted by Y for depth)
        # Using the state's sprite groups
        # We combine them for sorting
        all_entities = []
        all_entities.extend(state.enemies)
        all_entities.extend(state.towers)
        all_entities.extend(state.projectiles)
        # Base is an entity in all_sprites too usually, but let's be safe
        if hasattr(state, 'base'):
            all_entities.append(state.base)
            
        # Deduplicate if they are all in all_sprites
        # Actually state.all_sprites is best source if maintained correctly
        
        for sprite in sorted(state.all_sprites, key=lambda s: s.rect.bottom):
            surface.blit(sprite.image, sprite.rect)
            
        # 4. Draw Particles (On top of units)
        state.particles.draw(surface)
        
        # 5. UI Overlay
        self.draw_hud(surface, state)

    def draw_hud(self, surface, state):
        # Draw Panel
        surface.blit(self.hud_panel, (10, 10))
        
        # Stats
        gold_text = f"GOLD: {state.economy.gold}"
        lives_text = f"LIVES: {state.economy.lives}"
        era_text = f"ERA: {state.era_manager.current_era}"
        wave_text = f"WAVE: {state.wave_manager.current_wave_index + 1}"
        
        # Layout
        # Row 1
        surface.blit(self.font.render(gold_text, True, NEON_YELLOW), (30, 20))
        surface.blit(self.font.render(lives_text, True, RED), (250, 20))
        
        # Row 2
        surface.blit(self.small_font.render(era_text, True, NEON_CYAN), (30, 60))
        surface.blit(self.small_font.render(wave_text, True, NEON_MAGENTA), (250, 60))
        
        # Controls Hint
        hint = "BUILD: Click | START: 'S' | ERA: 'E'"
        surface.blit(self.small_font.render(hint, True, WHITE), (30, 90))
