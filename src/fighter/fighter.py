import src.core.config as config
import src.core.animation as animation
import src.core.mat3 as mat3
import src.render.primitives as primitives

def spawn_fighter(name1, name2):
    fighter1 = Fighter(name1, config.SPAWNS[0], 1)
    fighter2 = Fighter(name2, config.SPAWNS[1], -1)
    return fighter1, fighter2

class Fighter:
    def __init__ (self, name, x, facing):
        self.data = config.FIGHTERS[name]
        self.anims = animation.load_animations(name)
        self.current = "idle"
        self.state = "idle"
        self.hp = config.MAX_HP
        self.x = x
        self.y = config.GROUND_Y
        self.y_velocity = 0
        self.facing = facing
        self.has_hit = False

    def set_anim(self, animation_name):
        if animation_name != self.current:
            self.current = animation_name
            self.anims[self.current].reset()

    def update(self):
        self.anims[self.current].update()

    def update_state(self, inp, pressed):
        if self.state == "dead":
            self.apply_gravity()
            return

        # locked: wait for the animation to end
        if self.state in ("attack", "hit"):
            self.apply_gravity()
            if self.anims[self.current].finished():
                self.state = "idle" if self.on_ground() else "air"
            return

        if self.state == "air":
            self.walk(inp)
            self.apply_gravity()
            if self.on_ground():
                self.state = "idle"
            elif self.y_velocity > 0:
                self.set_anim("jump")
            else:
                self.set_anim("fall")
            return

        # idle / run: on the ground and free
        if pressed["attack"]:
            self.state = "attack"
            self.set_anim("attack1")
            self.has_hit = False
        elif pressed["jump"]:
            self.state = "air"
            self.y_velocity = config.JUMP_SPEED
            self.set_anim("jump")
        else:
            self.move(inp)
            self.state = self.current   # "run" or "idle"

    def take_damage(self, amount):
        if self.state == "dead":
            return
        self.hp -= amount
        if self.hp <= 0:
            self.hp = 0
            self.state = "dead"
            self.set_anim("death")
        else:
            self.state = "hit"
            self.set_anim("take_hit")
            self.anims["take_hit"].reset()   # restart even if already being hit

    def on_ground(self):
        return self.y <= config.GROUND_Y and self.y_velocity <= 0

    def apply_gravity(self):
        if not self.on_ground():
            self.y += self.y_velocity
            self.y_velocity -= config.GRAVITY
            if self.y <= config.GROUND_Y:   # landed
                self.y = config.GROUND_Y
                self.y_velocity = 0

    def walk(self, inp):
        if inp["left"]:
            self.x -= config.SPEED
        elif inp["right"]:
            self.x += config.SPEED
        self.clamp_to_screen()

    def move(self, inp):
        self.walk(inp)
        if inp["left"] or inp["right"]:
            self.set_anim("run")
        else:
            self.set_anim("idle")

    def clamp_to_screen(self):
        self.x = max(18, min(self.x, config.GAME_W - 18))

    def face(self, other):
        if self.state in ("attack", "hit", "dead"):
            return
        if other.x > self.x:
            self.facing = 1
        elif other.x < self.x:
            self.facing = -1

    def matrix(self):
        T = mat3.translate(self.x, self.y)
        S = mat3.scale(self.facing, 1)
        return mat3.multiply(T, S)

    def draw(self):
        anim = self.anims[self.current]
        texture = anim.texture
        w = texture[1] / anim.frames
        h = texture[2]
        px, py = self.data["pivot"]

        M = self.matrix()
        x0, y0 = mat3.apply(M, -px, -py)
        xf, yf = mat3.apply(M, w - px, h - py)
        u0, u1 = anim.get_uv()

        primitives.drawQuad(texture, x0, y0, xf, yf, u0, u1)

    def respawn(self, x, facing):
        self.hp = config.MAX_HP
        self.state = "idle"
        self.set_anim("idle")
        self.x = x
        self.y = config.GROUND_Y
        self.y_velocity = 0
        self.facing = facing
        self.has_hit = False