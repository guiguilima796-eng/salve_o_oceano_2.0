import pygame
import sys
import os
import random
import time

from config import WIDTH, HEIGHT, CAPTION, ICON, IMAGES_DIR, SOUNDS_DIR, NUM_TRASH
from engine.background import Background
from engine.player import Player
from engine.trash import Trash
from engine.particles import ParticleSystem
from engine.audio import AudioManager
from screens.menu import MenuScreen
from screens.ranking import RankingScreen
from screens.game_over import GameOverScreen
from screens.pause import PauseScreen
from db.ranking_db import criar_banco, registrar_jogador, atualizar_pontuacao

pygame.init()
criar_banco()

# window
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption(CAPTION)
try:
    icon = pygame.image.load(ICON)
    pygame.display.set_icon(icon)
except Exception:
    pass

clock = pygame.time.Clock()

# fonts
fonts = {
    'xl': pygame.font.Font(None, 64),
    'l': pygame.font.Font(None, 48),
    'm': pygame.font.Font(None, 36),
    's': pygame.font.Font(None, 24),
}

# load original images safely
def safe_load(path, fallback_color=(0, 0, 0)):
    try:
        return pygame.image.load(path)
    except Exception as e:
        print("Warning: couldn't load", path, ":", e)
        # create placeholder surface
        surf = pygame.Surface((800, 600))
        surf.fill(fallback_color)
        return surf

# ATENÇÃO: Verifique se 'background.jpg' é o nome correto da sua imagem de fundo do oceano.
BG = safe_load(os.path.join(IMAGES_DIR, 'background.jpg'), (20,100,180))
IN_BG = safe_load(os.path.join(IMAGES_DIR, 'bemVindo.jpg'), (70,160,220))
PG_BG = safe_load(os.path.join(IMAGES_DIR, 'pregame_screen.png'), (50,130,200))
GM_BG = safe_load(os.path.join(IMAGES_DIR, 'gameOver.jpg'), (200,50,50))
PLAYER_ORIG = safe_load(os.path.join(IMAGES_DIR, 'trash_bag.png'), (255,255,255))
TRASH_ORIG = safe_load(os.path.join(IMAGES_DIR, 'trash.png'), (255,255,255))

# create managers
background = Background(BG)
IN_background = Background(IN_BG)
PG_background = Background(PG_BG)
GM_background = Background(GM_BG)

background.resize(WIDTH, HEIGHT)
IN_background.resize(WIDTH, HEIGHT)
PG_background.resize(WIDTH, HEIGHT)
GM_background.resize(WIDTH, HEIGHT)

player = Player(PLAYER_ORIG, screen)

# trash list
trash_list = [Trash(TRASH_ORIG, screen, i) for i in range(NUM_TRASH)]

particles = ParticleSystem(screen)

audio = AudioManager(SOUNDS_DIR)
try:
    audio.load_music('beach.wav')
    audio.play_music()
except Exception:
    pass

# screens
assets = {'IN': IN_background.resized, 'PG': PG_background.resized}
menu = MenuScreen(screen, {'IN': IN_background.resized}, fonts)
ranking_screen = RankingScreen(screen, fonts)
game_over_screen = GameOverScreen(screen, fonts)
pause_screen = PauseScreen(screen, fonts)

# game variables
score = 0
lost_trash = 0
combo = 0
combo_timer = 0
level = 1
running = True
state = 'menu'

# get player name
def get_player_name():
    name = ''
    f = fonts['m']
    active = True
    while active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name.strip() != '':
                    return name
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                else:
                    if len(name) < 12 and event.unicode.isprintable():
                        name += event.unicode
        screen.fill((255,255,255))
        txt = f.render('Digite seu nome e pressione ENTER:', True, (6,57,112))
        screen.blit(txt, (50,200))
        name_txt = f.render(name, True, (6,57,112))
        screen.blit(name_txt, (50,260))
        pygame.display.update()
        clock.tick(30)

player_name = get_player_name()
registrar_jogador(player_name)

# helper to resize game objects
def resize_all(w, h):
    background.resize(w, h)
    IN_background.resize(w, h)
    PG_background.resize(w, h)
    GM_background.resize(w, h)
    player.resize()
    for t in trash_list:
        t.resize()

# main loop
while running:
    dt = clock.tick(60) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.VIDEORESIZE:
            screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            resize_all(event.w, event.h)
        if state == 'menu':
            res = menu.handle_event(event)
            if res == 'play':
                state = 'play'
            if res == 'ranking':
                state = 'ranking'
            if res == 'quit':
                running = False
        elif state == 'ranking':
            r = ranking_screen.handle_event(event)
            if r == 'back':
                state = 'menu'
        elif state == 'play':
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    state = 'pause'
                if event.key == pygame.K_f:
                    pygame.display.toggle_fullscreen()
            if event.type == pygame.KEYUP:
                pass
        elif state == 'pause':
            r = pause_screen.handle_event(event)
            if r == 'resume':
                state = 'play'
            if r == 'quit':
                running = False
        elif state == 'gameover':
            r = game_over_screen.handle_event(event)
            if r == 'retry':
                score = 0
                lost_trash = 0
                combo = 0
                for t in trash_list:
                    t.y = random.randint(-300, -10)
                    # CORREÇÃO: Resetar a posição X do lixo também
                    t.x = random.randint(0, max(0, screen.get_width() - t.image.get_width()))
                state = 'play'
            if r == 'quit':
                running = False

    # -- GAME STATE UPDATES --
    if state == 'menu':
        background.draw(screen)
        menu.draw()
    elif state == 'ranking':
        ranking_screen.draw()
    elif state == 'play':
        background.draw(screen)
        # player movement (simple keyboard hold)
        keys = pygame.key.get_pressed()
        dx = 0
        if keys[pygame.K_LEFT]:
            dx = -1
        if keys[pygame.K_RIGHT]:
            dx = 1
        player.move(dx)

        # update trash
        for t in trash_list:
            t.update()
            if t.off_screen():
                t.y = random.randint(-300, -10)
                t.x = random.randint(0, max(0, screen.get_width() - t.image.get_width()))
                lost_trash += 1
                combo = 0
            if t.collide_with(player):
                score += 50
                combo += 1
                combo_timer = 2.0
                particles.emit((t.x + t.image.get_width()/2, t.y + t.image.get_height()/2), count=15)
                snd = audio.load_sound('trash.wav')
                if snd:
                    snd.play()
                t.y = random.randint(-300, -10)
                t.x = random.randint(0, max(0, screen.get_width() - t.image.get_width()))

        # combo decay
        if combo > 0:
            combo_timer -= dt
            if combo_timer <= 0:
                combo = 0

        particles.update()

        # HUD
        score_txt = fonts['m'].render(f'Pontuação: {score}', True, (6,57,112))
        screen.blit(score_txt, (20,20))
        lost_txt = fonts['s'].render(f'Lixo solto: {lost_trash}', True, (6,57,112))
        screen.blit(lost_txt, (20,60))
        
        # Draw combo counter (Opcional, mas útil)
        if combo > 1:
            combo_txt = fonts['l'].render(f'COMBO x{combo}!', True, (255, 165, 0))
            screen.blit(combo_txt, (screen.get_width() - combo_txt.get_width() - 20, 20))

        # draw objects
        for t in trash_list:
            t.draw()
        player.draw()
        particles.draw()

        # win/lose
        if lost_trash >= 15:
            audio.stop_music()
            snd = audio.load_sound('losing.wav')
            if snd: snd.play()
            atualizar_pontuacao(player_name, score)
            state = 'gameover'
        if score >= 5000:
            audio.stop_music()
            snd = audio.load_sound('winning.wav')
            if snd: snd.play()
            atualizar_pontuacao(player_name, score)
            state = 'gameover'

    elif state == 'pause':
        background.draw(screen)
        pause_screen.draw()
    elif state == 'gameover':
        background.draw(screen)
        win = score >= 5000
        game_over_screen.draw(win=win)

    pygame.display.update()

pygame.quit()
sys.exit()