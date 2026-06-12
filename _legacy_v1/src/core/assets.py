import pygame
import os
from ..settings import *

class AssetManager:
    def __init__(self):
        self.sprites = {}
        self.fonts = {}
        self.load_assets()

    def load_assets(self):
        # Sprites
        self.load_sprite("tower", "sprites/tower.png", fallback_color=NEON_CYAN)
        self.load_sprite("enemy", "sprites/enemy.png", fallback_color=RED)
        self.load_sprite("base", "sprites/base.png", fallback_color=GREEN)

        # Audio
        self.load_audio()

    def load_audio(self):
        pygame.mixer.init()
        self.sounds = {}
        self.music = {}
        self.base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__))) 
        
        audio_dir = os.path.join(self.base_dir, 'assets', 'audio')
        if os.path.exists(audio_dir):
            for filename in os.listdir(audio_dir):
                if filename.endswith('.wav'):
                    name = filename.split('.')[0]
                    path = os.path.join(audio_dir, filename)
                    try:
                        self.sounds[name] = pygame.mixer.Sound(path)
                        self.sounds[name].set_volume(0.3) 
                    except Exception as e:
                        print(f"Failed to load sound {filename}: {e}")

    def play_sound(self, name):
        if name in self.sounds:
            self.sounds[name].play()
            
    def play_music(self, name):
        audio_dir = os.path.join(self.base_dir, 'assets', 'audio')
        path = os.path.join(audio_dir, f"{name}.wav")
        if os.path.exists(path):
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play(-1) # Loop

    def load_sprite(self, name, relative_path, fallback_color):
        full_path = os.path.join("assets", relative_path)
        if os.path.exists(full_path):
            try:
                # Load image
                image = pygame.image.load(full_path)
                
                # Check extension or name for alpha handling
                # Most pixel art assets without alpha channel use a specific background color (e.g. black or specific white)
                # If convert_alpha() is used on an image without per-pixel alpha, it keeps it opaque.
                # We need to explicitly set colorkey if it's not transparent.
                
                if relative_path.endswith('.png'):
                     image = image.convert_alpha()
                     # Hack: If the image has white corners (common in some packs), remove white
                     # But for now let's assume they are proper PNGs. 
                     # Wait, user said "white background".
                     # If the PNG has white background instead of alpha, we must remove it.
                     image.set_colorkey((255, 255, 255))
                else:
                     image = image.convert()
                     image.set_colorkey((0, 0, 0)) # Default usually black
                     
                self.sprites[name] = image
            except Exception as e:
                print(f"Error loading {name}: {e}")
                self.sprites[name] = self.create_fallback(fallback_color)
        else:
            print(f"Asset not found: {full_path}. Using fallback.")
            self.sprites[name] = self.create_fallback(fallback_color)

    def create_fallback(self, color):
        surface = pygame.Surface((64, 64))
        surface.fill(color)
        return surface

    def get_sprite(self, name):
        return self.sprites.get(name)
