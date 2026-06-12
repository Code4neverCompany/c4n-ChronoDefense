import pygame
import os
from ..settings import *

class AssetLoader:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AssetLoader, cls).__new__(cls)
            cls._instance.sprites = {}
            cls._instance.sounds = {}
            cls._instance.fonts = {}
            cls._instance.base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        return cls._instance

    def load_all(self):
        print("Initializing Asset Pipeline...")
        self._load_sprites()
        self._load_audio()
        print("Assets Loaded.")

    def _load_sprites(self):
        # Define manifest of assets to load
        manifest = {
             "tower": "sprites/tower.png",
             "enemy": "sprites/enemy.png",
             "base": "sprites/base.png",
             "menu_bg": "menu/background.png"
        }
        
        for name, rel_path in manifest.items():
            full_path = os.path.join(self.base_dir, "assets", rel_path)
            if os.path.exists(full_path):
                try:
                    img = pygame.image.load(full_path).convert_alpha()
                    # Standardization: Remove White Backgrounds if present (Legacy support)
                    if rel_path.endswith('.png'):
                         # Basic heuristic for pixel art packs
                         img.set_colorkey((255, 255, 255))
                    self.sprites[name] = img
                except Exception as e:
                    print(f"Failed to load sprite {name}: {e}")
                    self.sprites[name] = self._create_fallback(RED)
            else:
                 print(f"Missing Asset: {rel_path}")
                 self.sprites[name] = self._create_fallback(NEON_CYAN)

    def _load_audio(self):
        audio_dir = os.path.join(self.base_dir, "assets", "audio")
        if os.path.exists(audio_dir):
            for f in os.listdir(audio_dir):
                if f.endswith('.wav'):
                    name = f.split('.')[0]
                    try:
                        self.sounds[name] = pygame.mixer.Sound(os.path.join(audio_dir, f))
                        self.sounds[name].set_volume(0.3)
                    except:
                        pass

    def _create_fallback(self, color):
        s = pygame.Surface((64, 64))
        s.fill(color)
        return s

    def get_sprite(self, name):
        return self.sprites.get(name, self._create_fallback(WHITE))

    def play_sound(self, name):
        if name in self.sounds:
            self.sounds[name].play()

# Singleton Access
assets = AssetLoader()
