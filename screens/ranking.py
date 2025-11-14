import pygame
from db.ranking_db import obter_ranking

class RankingScreen:
    def __init__(self, screen, fonts):
        self.screen = screen
        self.fonts = fonts

    def draw(self):
        self.screen.fill((255,255,255))
        titulo = self.fonts['xl'].render('🏆 Ranking de Jogadores 🏆', True, (6,57,112))
        self.screen.blit(titulo, (50,30))
        rows = obter_ranking(10)
        y = 120
        for i, (nome, pts) in enumerate(rows, start=1):
            text = self.fonts['m'].render(f'{i}. {nome} — {pts} pts', True, (6,57,112))
            self.screen.blit(text, (80, y))
            y += 50
        info = self.fonts['s'].render('Pressione ENTER para voltar', True, (100,100,100))
        self.screen.blit(info, (50, self.screen.get_height()-60))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
            return 'back'
        return None
