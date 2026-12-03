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
        self.hp = config.MAX_HP
        self.x = x
        self.y = config.GROUND_Y
        self.y_velocity = 0
        self.facing = facing

    def set_anim(self, animation_name):
        if animation_name != self.current:
            self.current = animation_name
            self.anims[self.current].reset()
            
    def face(self, other):
        if other.x > self.x:
            self.facing = 1
        elif other.x < self.x:
            self.facing = -1

    def update(self):
        self.anims[self.current].update()

    def matrix(self):
        T = mat3.translate(self.x, self.y)
        S = mat3.scale(self.facing, 1)
        return mat3.multiply(T, S)

    def draw(self):
        anim = self.anims[self.current]
        texture = anim.texture
        w = texture[1] / anim.frames
        h = texture[2]
        px,py = self.data["pivot"]

        M = self.matrix()
        x0, y0 = mat3.apply(M, -px, -py)
        xf, yf = mat3.apply(M, w - px, h -py)
        u0, u1 = anim.get_uv()

        primitives.drawQuad(texture,x0,y0,xf,yf,u0,u1)

    def clamp_to_screen(self):
        self.x = max(18, min(self.x, config.GAME_W -18))

    def move(self, inp):
        if inp["left"]:
            self.x -= config.SPEED
            self.set_anim("run")
        elif inp["right"]:
            self.x += config.SPEED
            self.set_anim("run")
        else:
            self.set_anim("idle")

        self.clamp_to_screen()