import os
os.environ["SDL_WINDOWID"] = "#canvas"  # Verknüpfe SDL mit dem Canvas

from miniworlds import Circle, Rectangle
from miniworlds_physics import PhysicsWorld

world = PhysicsWorld(400, 300)
world.gravity = (0, 500)
world.add_background((30, 34, 48))

# Statischer Boden, auf dem die Bälle aufkommen
floor = Rectangle((200, 285), 380, 20)
floor.color = (90, 95, 110)
floor.physics.simulation = "static"


class Ball(Circle):
    def on_touching_rectangle(self, other, info):
        # Kollisions-Callback aus dem pymunk-WASM-Laufzeit im Browser
        self.color = (255, 210, 90)


for index, x in enumerate((80, 160, 240, 320)):
    ball = Ball((x, 40 + 30 * index), 12)
    ball.color = (220, 90, 90)
    ball.physics.shape_type = "circle"

world.run()
