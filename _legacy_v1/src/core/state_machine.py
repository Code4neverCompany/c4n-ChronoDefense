from abc import ABC, abstractmethod
import pygame
import math
import os
from ..settings import *

class State(ABC):
    def __init__(self, game):
        self.game = game

    @abstractmethod
    def handle_input(self, events):
        pass

    @abstractmethod
    def update(self, dt):
        pass

    @abstractmethod
    def draw(self, surface):
        pass

class MenuState(State):
    def __init__(self, game):
        super().__init__(game)
        self.font = pygame.font.Font(None, 74)
        self.btn_font = pygame.font.Font(None, 48)
        
        # Load Background
        bg_path = os.path.join("assets", "menu", "background.png")
        try:
             self.bg_image = pygame.image.load(bg_path).convert()
             self.bg_image = pygame.transform.scale(self.bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        except Exception as e:
             print(f"Failed to load menu bg: {e}")
             self.bg_image = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
             self.bg_image.fill((20, 20, 40)) # Fallback dark blue

        # Buttons
        from ..ui.button import Button
        
        def start_game():
            self.game.change_state(GameState(self.game))
            
        def exit_game():
            self.game.running = False
            
        self.buttons = [
            Button("DEPLOY DEFENSES", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50), self.btn_font, start_game),
            Button("EXIT SYSTEM", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 120), self.btn_font, exit_game)
        ]
        
        # Title Animation
        self.title_surf = self.font.render("c4n-ChronoDefense", True, NEON_CYAN)
        self.title_rect = self.title_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.timer = 0

    def handle_input(self, events):
        for event in events:
            for btn in self.buttons:
                btn.handle_event(event)
            # Fail-safe keyboard
            if event.type == pygame.KEYDOWN:
                 if event.key == pygame.K_RETURN:
                      self.buttons[0].action()

    def update(self, dt):
        self.timer += dt
        # Pulse Effect
        scale = 1.0 + 0.05 * math.sin(self.timer * 3)
        center = self.title_rect.center
        self.scaled_title = pygame.transform.scale(self.title_surf, 
                                                   (int(self.title_rect.width * scale), 
                                                    int(self.title_rect.height * scale)))
        self.scaled_rect = self.scaled_title.get_rect(center=center)

    def draw(self, surface):
        surface.blit(self.bg_image, (0, 0))
        
        # Draw tech overlay grid (light)
        # (Optional polish)
        
        # Draw Title with Pulse
        # Shadow
        shadow_rect = self.scaled_rect.copy()
        shadow_rect.move_ip(4, 4)
        shadow_surf = self.scaled_title.copy()
        shadow_surf.fill(BLACK, special_flags=pygame.BLEND_RGBA_MULT)
        surface.blit(shadow_surf, shadow_rect)
        
        surface.blit(self.scaled_title, self.scaled_rect)
        
        for btn in self.buttons:
            btn.draw(surface)

class GameState(State):
    def __init__(self, game):
        super().__init__(game)
        
        # 1. Initialize Event Bus
        from .event_bus import events
        self.events = events
        
        # 2. Initialize Systems
        from ..data.map import MAP_LAYOUT
        from ..systems.grid import Grid
        from ..systems.pathfinding import Pathfinder
        from ..systems.economy import Economy
        from ..systems.era_manager import EraManager
        from ..systems.wave_manager import WaveManager
        from ..systems.render_system import RenderSystem
        from ..systems.input_system import InputSystem
        
        # Core Systems
        self.grid = Grid(MAP_LAYOUT)
        self.pathfinder = Pathfinder(self.grid)
        self.waypoints = self.pathfinder.get_waypoints()
        self.economy = Economy()
        self.era_manager = EraManager()
        self.wave_manager = WaveManager(game)
        
        # Engine Systems
        self.input_system = InputSystem(game)
        self.input_system.inject_dependencies(self.grid, self.economy)
        
        self.render_system = RenderSystem(game)
        
        # Subscriptions
        self.events.subscribe("request_build", self.on_build_request)
        self.events.subscribe("start_wave", lambda _: self.wave_manager.start_next_wave())
        self.events.subscribe("advance_era", lambda _: self.era_manager.advance_era())
        self.events.subscribe("request_menu", lambda _: self.game.change_state(MenuState(self.game)))
        
        # Groups
        self.all_sprites = pygame.sprite.Group()
        self.towers = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.projectiles = pygame.sprite.Group()
        self.particles = pygame.sprite.Group()
        
        # Entities
        from ..entities import Entity
        
        # Spawn Base
        if self.waypoints:
             base_pos = self.waypoints[-1]
             base_pos = (base_pos[0], base_pos[1] - 16) 
             self.base = Entity(game, [self.all_sprites], "base", base_pos)
        else:
             center_pos = (SCREEN_WIDTH // 2 - 32, SCREEN_HEIGHT // 2 - 32)
             self.base = Entity(game, [self.all_sprites], "base", center_pos)
             
        # Audio
        # Use new AssetLoader singleton (or via game wrapper if we updated main.py, but let's use the module level for now)
        from .asset_loader import assets
        if "bgm" in assets.sounds:
             # Music isn't in sounds dict usually, handled separately?
             # For this refactor, let's keep the old music path or updgrader loader
             # Let's fallback to old method for music to ensure loop
             self.game.assets.play_music("bgm") 
        else:
             self.game.assets.play_music("bgm")

    def on_build_request(self, data):
        cost = data['cost']
        if self.economy.can_afford(cost):
            self.economy.spend(cost)
            iso_x, iso_y = self.grid.cart_to_iso(data['col'], data['row'])
            from ..entities import Tower
            Tower(self.game, (iso_x, iso_y))
        else:
            print("Insufficient Funds")

    def handle_input(self, events):
        for event in events:
            self.input_system.handle_input(event, self)

    def update(self, dt):
        self.wave_manager.update(dt)
        self.enemies.update(dt) 
        self.towers.update(dt)
        self.projectiles.update(dt)
        self.particles.update(dt)
        
        # Collision Logic (Should be in LogicSystem, but kept here for MVP Refactor)
        for enemy in self.enemies:
            if enemy.position.distance_to(self.base.position) < 20: 
                enemy.kill()
                if self.economy.lose_life():
                    print("GAME OVER")
                    self.game.change_state(MenuState(self.game))

    def draw(self, surface):
        self.render_system.draw(surface, self)
