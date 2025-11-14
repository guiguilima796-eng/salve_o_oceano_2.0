import pygame
from engine.ui import Button

class MenuScreen:
    def __init__(self, screen, assets, fonts):
        self.screen = screen
        self.assets = assets
        self.fonts = fonts
        w, h = screen.get_size()
        btn_w, btn_h = 220, 60
        cx = w//2 - btn_w//2
        self.play_btn = Button((cx, 250, btn_w, btn_h), 'Jogar', fonts['m'])
        self.ranking_btn = Button((cx, 330, btn_w, btn_h), 'Ranking', fonts['m'])
        self.credits_btn = Button((cx, 410, btn_w, btn_h), 'Créditos', fonts['m'])
        self.quit_btn = Button((cx, 490, btn_w, btn_h), 'Sair', fonts['m'])

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos
            if self.play_btn.is_hover(pos):
                return 'play'
            if self.ranking_btn.is_hover(pos):
                return 'ranking'
            if self.credits_btn.is_hover(pos):
                return 'credits'
            if self.quit_btn.is_hover(pos):
                return 'quit'
        return None

    def draw(self):
        try:
            self.screen.blit(self.assets['IN'], (0,0))
        except Exception:
            self.screen.fill((20,100,180))
        self.play_btn.draw(self.screen)
        self.ranking_btn.draw(self.screen)
        self.credits_btn.draw(self.screen)
        self.quit_btn.draw(self.screen)
