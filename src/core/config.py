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
LOOP_ANIMS = ["idle", "run", "jump", "fall"]

# SPAWN POINTS
SPAWNS = [36, GAME_W-36]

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