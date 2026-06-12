import pygame
from .entity import Entity

class Projectile(Entity):
    def __init__(self, game, position, target):
        # We need to access the GameState's projectile group.
        # Assuming GameState is accessible via game.current_state
        groups = [game.current_state.all_sprites, game.current_state.projectiles]
        super().__init__(game, groups, "base", position) # Re-using 'base' sprite as temp bullet (or rect)
        
        # Override image with a small yellow circle/rect for now
        self.image = pygame.Surface((10, 10))
        self.image.fill((255, 255, 0)) # Yellow
        self.rect = self.image.get_rect(center=position)
        
        self.target = target
        self.speed = 400
        self.damage = 2

    def update(self, dt):
        if not self.target.alive():
            self.kill()
            return

        # Move towards target
        target_pos = pygame.math.Vector2(self.target.rect.center)
        direction = target_pos - self.position
        dist = direction.length()
        
        if dist < 10: # Hit
            self.game.assets.play_sound("hit")
            self.target.take_damage(self.damage)
            self.kill()
        else:
            direction.normalize_ip()
            self.position += direction * self.speed * dt
            self.rect.center = round(self.position.x), round(self.position.y)
