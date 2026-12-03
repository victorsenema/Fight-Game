import src.core.config as config
import src.core.collision as collision
import src.render.primitives as primitives

def draw_health_bars(p1, p2):
    y0 = config.BAR_Y
    yf = config.BAR_Y + config.BAR_H

    fill1 = int(config.BAR_W * p1.hp / config.MAX_HP)
    x0 = config.BAR_MARGIN
    primitives.draw_rect(x0, y0, x0 + fill1, yf, config.LIFE_START, config.LIFE_END)
    primitives.draw_rect(x0 + fill1, y0, x0 + config.BAR_W, yf, config.BAR_BG, config.BAR_BG)

    fill2 = int(config.BAR_W * p2.hp / config.MAX_HP)
    x0 = config.GAME_W - config.BAR_MARGIN - config.BAR_W
    primitives.draw_rect(x0, y0, x0 + config.BAR_W - fill2, yf, config.BAR_BG, config.BAR_BG)
    primitives.draw_rect(x0 + config.BAR_W - fill2, y0, x0 + config.BAR_W, yf, config.LIFE_END, config.LIFE_START)

def draw_debug(p1, p2):
    for p in (p1, p2):
        hurtbox = collision.world_box(p, p.data["hurtbox"])
        primitives.draw_box_outline(hurtbox, config.HURTBOX_COLOR)
        if p.state == "attack":
            hitbox = collision.world_box(p, p.data["hitbox"])
            primitives.draw_box_outline(hitbox, config.HITBOX_COLOR)

def is_round_over(p1, p2):
    return p1.state == "dead" or p2.state == "dead"

def restart(p1, p2):
    p1.respawn(config.SPAWNS[0], 1)
    p2.respawn(config.SPAWNS[1], -1)