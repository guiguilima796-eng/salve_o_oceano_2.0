import pygame
import random

class Trash:
    def __init__(self, image_surface, screen, index=0):
        self.original = image_surface.convert_alpha()
        self.screen = screen
        self.type = index  # can be used for different scores
        self.scale_image()
        sw, sh = screen.get_size()
        self.x = random.randint(0, max(0, sw - self.image.get_width()))
        self.y = random.randint(-300, -10)
        self.vy = random.uniform(1.0, 3.0)
        self.vx = random.choice([-1, 1]) * random.uniform(0.5, 1.5)

    def scale_image(self):
        sw, sh = self.screen.get_size()
        w = int(sw * 0.06)
        h = int(w * (self.original.get_height() / self.original.get_width()))
        self.image = pygame.transform.smoothscale(self.original, (w, h))

    def resize(self):
        self.scale_image()

    def update(self):
        self.y += self.vy
        self.x += self.vx
        sw, sh = self.screen.get_size()
        if self.x < 0:
            self.x = 0
            self.vx *= -1
        if self.x > sw - self.image.get_width():
            self.x = sw - self.image.get_width()
            self.vx *= -1

    def draw(self):
        self.screen.blit(self.image, (int(self.x), int(self.y)))

    def off_screen(self):
        sw, sh = self.screen.get_size()
        return self.y > sh + 50

    def collide_with(self, player):
        pr = pygame.Rect(player.x, player.y, player.image.get_width(), player.image.get_height())
        tr = pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())
        return pr.colliderect(tr)
