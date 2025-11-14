import pygame
import random

class Particle:
    def __init__(self, pos, screen):
        self.screen = screen
        self.x, self.y = pos
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-3, -1)
        self.life = random.randint(20, 60)
        self.size = random.randint(2, 6)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.1
        self.life -= 1

    def draw(self):
        if self.life > 0:
            alpha = max(0, min(255, int(255 * (self.life / 60))))
            surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(surf, (255, 255, 255, alpha), (self.size, self.size), self.size)
            self.screen.blit(surf, (int(self.x), int(self.y)))

class ParticleSystem:
    def __init__(self, screen):
        self.screen = screen
        self.particles = []

    def emit(self, pos, count=10):
        for _ in range(count):
            self.particles.append(Particle(pos, self.screen))

    def update(self):
        for p in self.particles[:]:
            p.update()
            if p.life <= 0:
                self.particles.remove(p)

    def draw(self):
        for p in self.particles:
            p.draw()
