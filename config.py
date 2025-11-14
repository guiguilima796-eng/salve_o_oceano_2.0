import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, 'assets')
IMAGES_DIR = os.path.join(ASSETS_DIR, 'images')
SOUNDS_DIR = os.path.join(ASSETS_DIR, 'sounds')

# Window default
WIDTH, HEIGHT = 1000, 700
CAPTION = "Salve o Oceano"
ICON = os.path.join(IMAGES_DIR, 'icon.png')

# Game settings
NUM_TRASH = 10
PLAYER_BASE_SCALE = 0.12  # fraction of width
TRASH_BASE_SCALE = 0.06
PARTICLE_COUNT = 20

# Database
DB_PATH = os.path.join(BASE_DIR, 'db', 'ranking.db')
