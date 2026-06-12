import pygame

class Entity(pygame.sprite.Sprite):
    def __init__(self, game, groups, image_key, position):
        super().__init__(groups)
        self.game = game
        self.image = self.game.assets.get_sprite(image_key)
        self.rect = self.image.get_rect(topleft=position)
        self.position = pygame.math.Vector2(position)

    def update(self, dt):
        pass
