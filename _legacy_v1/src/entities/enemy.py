import pygame
from .entity import Entity

class Enemy(Entity):
    def __init__(self, game, position, waypoints=[]):
        super().__init__(game, game.enemies, "enemy", position)
        
        # Era Scaling
        era_manager = game.current_state.era_manager
        hp_mult = era_manager.get_enemy_health_multiplier()
        speed_mult = era_manager.get_enemy_speed_multiplier()
        
        self.speed = 100 * speed_mult
        self.health = 10 * hp_mult
        self.waypoints = waypoints
        self.current_waypoint_index = 0

        
        if self.waypoints:
             self.position = pygame.math.Vector2(self.waypoints[0])
             self.rect.center = self.position

    def update(self, dt):
        if not self.waypoints or self.current_waypoint_index >= len(self.waypoints):
            self.kill() # Reached end
            return

        target = pygame.math.Vector2(self.waypoints[self.current_waypoint_index])
        direction = target - self.position
        dist = direction.length()
        
        if dist < 5: # Reached waypoint
            self.current_waypoint_index += 1
        else:
            direction.normalize_ip()
            self.position += direction * self.speed * dt
            self.rect.center = round(self.position.x), round(self.position.y)

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.game.current_state.economy.earn(10) # Kill Reward
            self.game.assets.play_sound("explosion")
            self.spawn_particles()
            self.kill()

    def spawn_particles(self):
        from .particle import Particle
        # 20 Particles
        for _ in range(20):
            # Pass (groups, pos, color)
            # Access particles group via game state
            Particle([self.game.current_state.particles], self.rect.center, (255, 0, 0)) # Red explosion



