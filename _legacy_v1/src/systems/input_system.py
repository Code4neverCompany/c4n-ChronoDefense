import pygame
from ..core.event_bus import events

class InputSystem:
    def __init__(self, game):
        self.game = game
        self.grid = None # Will be injected
        self.economy = None # Will be injected

    def inject_dependencies(self, grid, economy):
        self.grid = grid
        self.economy = economy

    def handle_input(self, event, current_state):
        # 1. Global Keys
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                events.publish("request_menu")
            if event.key == pygame.K_s:
                events.publish("start_wave")
            if event.key == pygame.K_e:
                events.publish("advance_era")

        # 2. Mouse Interaction (Build)
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.grid and self.economy:
                self._handle_build_click()

    def _handle_build_click(self):
        col, row = self.grid.get_cell_at_mouse()
        if self.grid.is_buildable(col, row):
            build_event = {
                "col": col, 
                "row": row,
                "cost": 50
            }
            events.publish("request_build", build_event)
        else:
            print("Invalid Build Pos")
