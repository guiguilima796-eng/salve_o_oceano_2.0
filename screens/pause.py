import pygame

class PauseScreen:
    def __init__(self, screen, fonts):
        self.screen = screen
        self.fonts = fonts

    def draw(self):
        overlay = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        overlay.fill((0,0,0,150))
        self.screen.blit(overlay, (0,0))
        txt = self.fonts['l'].render('Pausado', True, (255,255,255))
        self.screen.blit(txt, ((self.screen.get_width()-txt.get_width())//2, 200))
        info = self.fonts['s'].render('Pressione C para continuar ou Q para sair', True, (240,240,240))
        self.screen.blit(info, ((self.screen.get_width()-info.get_width())//2, 500))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                return 'resume'
            if event.key == pygame.K_q:
                return 'quit'
        return None
