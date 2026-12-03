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

#  CHAR ANIMATIONS CONFIG
ANIM_SPEED = 6
ANIMATIONS = ["idle", "run", "jump", "fall"]

# KEYS CONFIG
P1_KEYS = { "left"  : glfw.KEY_A,
            "right" : glfw.KEY_D,
            "jump"  : glfw.KEY_W,
            "attack": glfw.KEY_F}

P2_KEYS = { "left"  : glfw.KEY_LEFT,
            "right" : glfw.KEY_RIGHT,
            "jump"  : glfw.KEY_UP,
            "attack": glfw.KEY_L}

# FIGHTERS
FIGHTERS = {
    "martial_hero": {
        "pivot":         (95, 122),
        "hurtbox":       (-18, -54, 18, 0),
        "hitbox":        (15, -60, 88, -10),
        "active_frames": (4, 5),
    },
    "martial_hero_2": {
        "pivot":         (98, 128),
        "hurtbox":       (-18, -54, 18, 0),
        "hitbox":        (15, -60, 88, -10),
        "active_frames": (2, 2),
    },
}