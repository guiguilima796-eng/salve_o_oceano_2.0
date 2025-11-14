# Arquivo: engine/background.py

import pygame

class Background:
    def __init__(self, image_surface):
        # armazena a surface original
        self.original = image_surface.convert()
        self.resized = self.original
        # Cor de preenchimento para as bordas não cobertas (o azul que você usou como fallback)
        self.fill_color = (20, 100, 180) 

    def resize(self, w, h, cover=True):
        # O seu código de resize para manter a proporção e cobrir/conter está correto.
        ow, oh = self.original.get_size()
        orig_ratio = ow / oh
        target_ratio = w / h

        if cover:
            # Garante que a imagem cobre toda a tela
            if target_ratio > orig_ratio:
                new_w = w
                new_h = int(w / orig_ratio)
            else:
                new_h = h
                new_w = int(h * orig_ratio)
        else:
            # Contain
            if target_ratio > orig_ratio:
                new_h = h
                new_w = int(h * orig_ratio)
            else:
                new_w = w
                new_h = int(w / orig_ratio)

        self.resized = pygame.transform.smoothscale(self.original, (new_w, new_h))

    def draw(self, screen):
        # 1. NOVO: Preenche a tela inteira com a cor sólida primeiro.
        # Isso garante que as bordas vazias não fiquem com o artefato de repetição.
        screen.fill(self.fill_color) 

        # 2. Desenha a imagem redimensionada e centralizada.
        sw, sh = screen.get_size()
        rw, rh = self.resized.get_size()
        
        # centraliza a imagem
        x = (sw - rw) // 2
        y = (sh - rh) // 2
        screen.blit(self.resized, (x, y))