import glfw

# WINDOW CONFIG
GAME_W = 400
GAME_H = 240
SCALE = 3

# GAME CONFIG
TICK_RATE = 60
GROUND_Y = 20

# CHAR STATS CONFIG
SPEED = 2 # 2 PIXELS PER TICK
MAX_HP = 100
DAMAGE = 10

# JUMP
JUMP_SPEED = 6
GRAVITY = 0.35

#  CHAR ANIMATIONS CONFIG
ANIM_SPEED = 6
LOOP_ANIMS = ["idle", "run", "jump", "fall"]

# SPAWN POINTS
SPAWNS = [36, GAME_W-36]

BAR_W = 150
BAR_H = 8
BAR_Y = 222
BAR_MARGIN = 10
LIFE_START = [50, 107, 48]
LIFE_END = [104, 217, 100]
BAR_BG = [40, 40, 40]

# DEBUG TEST
HURTBOX_COLOR = [80, 160, 255]
HITBOX_COLOR = [255, 60, 60]

# O BAGULHO
LAYER_DRIFT = [0.0375, 0.15, 0.0]


# KEYS CONFIG
P1_KEYS = { "left"  : glfw.KEY_A,
            "right" : glfw.KEY_D,
            "jump"  : glfw.KEY_W,
            "attack": glfw.KEY_Q}

P2_KEYS = { "left"  : glfw.KEY_LEFT,
            "right" : glfw.KEY_RIGHT,
            "jump"  : glfw.KEY_UP,
            "attack": glfw.KEY_END}

# FIGHTERS
FIGHTERS = {
    "martial_hero": {
        "pivot":         (95, 78),
        "hurtbox":       (-18, 0, 18, 54),
        "hitbox":        (15, 10, 88, 60),
        "active_frames": (4, 5),
    },
    "martial_hero_2": {
        "pivot":         (98, 72),
        "hurtbox":       (-18, 0, 18, 54),
        "hitbox":        (15, 10, 88, 60),
        "active_frames": (2, 2),
    },
}