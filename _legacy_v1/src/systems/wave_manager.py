import pygame

class WaveManager:
    def __init__(self, game):
        self.game = game
        # Config: count, interval (s), enemy_type (placeholder)
        self.waves = [
            {'count': 5, 'interval': 2.0},
            {'count': 10, 'interval': 1.5},
            {'count': 15, 'interval': 1.0},
            {'count': 20, 'interval': 0.5},
        ]
        self.current_wave_index = 0
        self.enemies_remaining_to_spawn = 0
        self.spawn_timer = 0
        self.spawn_interval = 0
        self.is_spawning = False
        self.wave_complete = False

    def start_next_wave(self):
        if self.current_wave_index < len(self.waves):
            wave_config = self.waves[self.current_wave_index]
            self.enemies_remaining_to_spawn = wave_config['count']
            self.spawn_interval = wave_config['interval']
            self.spawn_timer = 0
            self.is_spawning = True
            self.wave_complete = False
            print(f"Starting Wave {self.current_wave_index + 1}")
        else:
            print("All Waves Complete!")

    def update(self, dt):
        if self.is_spawning:
            self.spawn_timer += dt
            if self.spawn_timer >= self.spawn_interval:
                self.spawn_timer = 0
                self.spawn_enemy()
                self.enemies_remaining_to_spawn -= 1
                
                if self.enemies_remaining_to_spawn <= 0:
                    self.is_spawning = False
                    self.current_wave_index += 1
                    
        # Check if wave is truly complete (all spawned AND all dead)
        if not self.is_spawning and len(self.game.current_state.enemies) == 0:
            if not self.wave_complete:
                print("Wave Cleaned Up")
                self.wave_complete = True
                # Auto start next wave for MVP? Or wait for player?
                # Let's wait for player input (implemented in GameState)

    def spawn_enemy(self):
        # Access GameState to spawn
        # Harden: Ensure current state is GameState
        from ..core.state_machine import GameState
        current_state = self.game.current_state
        
        if not isinstance(current_state, GameState):
            print("Warning: Attempted to spawn enemy in non-game state.")
            return

        # Need waypoints
        waypoints = current_state.waypoints
        from ..entities import Enemy
        # Pass Era multipliers here (via GameState access)
        Enemy(self.game, waypoints[0], waypoints)
