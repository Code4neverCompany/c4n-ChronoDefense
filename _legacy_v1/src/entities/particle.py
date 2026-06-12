import pygame
import random

class Particle(pygame.sprite.Sprite):
    def __init__(self, groups, pos, color):
        super().__init__(groups)
        self.image = pygame.Surface((4, 4))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=pos)
        
        # Physics
        speed = random.uniform(50, 200)
        angle = random.uniform(0, 360)
        # Random velocity vector
        self.velocity = pygame.math.Vector2(1, 0).rotate(angle) * speed
        
        self.lifetime = random.uniform(0.5, 1.0) # Seconds
        self.original_lifetime = self.lifetime

    def update(self, dt):
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()
            return
            
        # Move
        self.rect.move_ip(self.velocity * dt)
        
        # Simple drag
        self.velocity *= 0.95
        
        # Fade out (Alpha) - Pygame Surface Alpha
        alpha = int(255 * (self.lifetime / self.original_lifetime))
        self.image.set_alpha(alpha)
