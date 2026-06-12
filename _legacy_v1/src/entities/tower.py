import pygame
from .entity import Entity

class Tower(Entity):
    def __init__(self, game, position):
        super().__init__(game, game.towers, "tower", position)
        self.range = 250 # Increased range
        self.cooldown = 0.5
        self.timer = 0
        self.target = None

    def update(self, dt):
        self.timer += dt
        
        # Simple cooldown check
        if self.timer >= self.cooldown:
            self.find_target()
            if self.target:
                self.shoot()
                self.timer = 0

    def find_target(self):
        # Access enemies group from GameState
        enemies = self.game.current_state.enemies
        closest_dist = self.range
        self.target = None
        
        for enemy in enemies:
            dist = self.position.distance_to(enemy.position)
            if dist < closest_dist:
                closest_dist = dist
                self.target = enemy

    def shoot(self):
        from .projectile import Projectile
        Projectile(self.game, self.rect.center, self.target)
        self.game.assets.play_sound("shoot")

