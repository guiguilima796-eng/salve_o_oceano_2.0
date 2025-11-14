import pygame
import os

class AudioManager:
    def __init__(self, sounds_dir):
        self.sounds_dir = sounds_dir
        try:
            pygame.mixer.init()
        except Exception as e:
            print("Warning: mixer init failed:", e)

    def load_music(self, filename):
        path = os.path.join(self.sounds_dir, filename)
        try:
            pygame.mixer.music.load(path)
        except Exception as e:
            print('Erro carregando musica:', e)

    def play_music(self, loops=-1):
        try:
            pygame.mixer.music.play(loops)
        except Exception as e:
            print('Erro tocando musica:', e)

    def stop_music(self):
        pygame.mixer.music.stop()

    def load_sound(self, filename):
        path = os.path.join(self.sounds_dir, filename)
        try:
            return pygame.mixer.Sound(path)
        except Exception as e:
            # print('Erro carregando som:', e)
            return None
