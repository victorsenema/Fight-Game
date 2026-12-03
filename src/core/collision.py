import src.core.config as config
import src.core.mat3 as mat3

def world_box(fighter, box):
    x0, y0, x1, y1 = box
    M = fighter.matrix()
    ax, ay = mat3.apply(M, x0, y0)
    bx, by = mat3.apply(M, x1, y1)
    return (min(ax, bx), min(ay, by), max(ax, bx), max(ay, by))
def overlap(a, b):
    a_left, a_bottom, a_right, a_top = a
    b_left, b_bottom, b_right, b_top = b
    return (a_left < b_right and
            a_right > b_left and
            a_bottom < b_top and
            a_top > b_bottom)

def can_hit(attacker, target):
    if attacker.state != "attack" or attacker.has_hit:
        return False
    if target.state == "dead":
        return False

    first, last = attacker.data["active_frames"]
    frame = attacker.anims[attacker.current].current_frame()
    if not (first <= frame <= last):
        return False

    hitbox = world_box(attacker, attacker.data["hitbox"])
    hurtbox = world_box(target, target.data["hurtbox"])
    return overlap(hitbox, hurtbox)

def resolve_hits(p1, p2):
    hits = []
    if can_hit(p1, p2):
        hits.append((p1, p2))
    if can_hit(p2, p1):
        hits.append((p2, p1))

    for attacker, target in hits:
        attacker.has_hit = True
        target.take_damage(config.DAMAGE)