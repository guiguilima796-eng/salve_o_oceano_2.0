import pygame

class GameOverScreen:
    def __init__(self, screen, fonts):
        self.screen = screen
        self.fonts = fonts

    def draw(self, win=False):
        self.screen.fill((255,255,255))
        if win:
            text = self.fonts['l'].render('VOCÊ SALVOU O OCEANO!', True, (6,57,112))
        else:
            text = self.fonts['l'].render('GAME OVER', True, (253,59,50))
        rw = text.get_width()
        self.screen.blit(text, ((self.screen.get_width() - rw)//2, 200))
        info = self.fonts['s'].render('Pressione Y para jogar novamente ou N para sair', True, (80,80,80))
        self.screen.blit(info, (50, 500))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_y:
                return 'retry'
            if event.key == pygame.K_n:
                return 'quit'
        return None
