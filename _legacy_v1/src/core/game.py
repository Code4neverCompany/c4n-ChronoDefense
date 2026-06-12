import pygame
import sys
from ..settings import *
from .state_machine import MenuState

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Managers
        # Managers
        from .assets import AssetManager # Legacy wrapper (keep for now if needed by other legacy parts)
        self.assets = AssetManager()
        
        # New Pipeline Init
        from .asset_loader import assets as new_assets
        new_assets.load_all()
        
        self.state_stack = []
        self.current_state = None
        self.change_state(MenuState(self))

    def change_state(self, state):
        if self.state_stack:
            self.state_stack.pop()
        self.state_stack.append(state)
        self.current_state = self.state_stack[-1]

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0 
            self.handle_events()
            self.update(dt)
            self.draw()
        
        pygame.quit()
        sys.exit()

    def handle_events(self):
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
        
        if self.current_state:
            self.current_state.handle_input(events)

    def update(self, dt):
        if self.current_state:
            self.current_state.update(dt)

    def draw(self):
        if self.current_state:
            self.current_state.draw(self.screen)
        pygame.display.flip()
