import pygame

class Player:
    def __init__(self, image_surface, screen):
        self.original = image_surface.convert_alpha()
        self.image = self.original
        self.screen = screen
        sw, sh = screen.get_size()
        self.w = int(sw * 0.12)
        self.h = int(self.w * (self.original.get_height() / self.original.get_width()))
        self.scale(self.w, self.h)
        self.x = sw // 2 - self.image.get_width() // 2
        self.y = sh - self.image.get_height() - 20
        self.speed = max(4, sw // 250)
        self.anim_phase = 0

    def scale(self, w, h):
        self.image = pygame.transform.smoothscale(self.original, (w, h))

    def resize(self):
        sw, sh = self.screen.get_size()
        self.w = int(sw * 0.12)
        self.h = int(self.w * (self.original.get_height() / self.original.get_width()))
        self.scale(self.w, self.h)
        self.y = sh - self.image.get_height() - 20

    def draw(self):
        self.screen.blit(self.image, (self.x, self.y))

    def move(self, dx):
        self.x += dx * self.speed
        sw, sh = self.screen.get_size()
        max_x = sw - self.image.get_width()
        if self.x < 0:
            self.x = 0
        if self.x > max_x:
            self.x = max_x
