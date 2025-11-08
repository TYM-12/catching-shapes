import random
import time
import turtle

from Shape import Shape
from Text import Text


class Game:
    def __init__(self):
        self.win = turtle.Screen()
        self.win.bgcolor("white")
        self.win.title("Catch the Circles!")
        self.win.tracer(0)
        self.shapes = []
        self.score = 0
        self.start_time = time.time()
        self.duration = 30
        self.score_text = Text(-200, 250, f"Score: {self.score}")
        self.time_text = Text(200, 250, f"Time: {self.duration}")
    def create_shapes(self):
        x = random.randint(-200, 200)
        y = 250
        shape = random.choice(["circle", "square", "triangle"])
        color = random.choice(["red", "blue", "green", "yellow", "purple", "orange"])
        new_shape = Shape(x, y, shape, color)
        new_shape.show()
        self.shapes.append(new_shape)
    def move_shapes(self):
        for shape in self.shapes:
            shape.move()
            if shape.shape.ycor() < -250:
                self.shapes.remove(shape)
                shape.hide()
    def on_shape_click(self, x, y):
        for shape in self.shapes[:]:
            print(shape.shape.shape() == "circle")
            print(shape.shape.shape())
            if shape.shape.distance(x, y) < 40 and shape.shape.shape() == "circle":
                shape.hide()
                self.shapes.remove(shape)
                print(self.score)
                self.score += 1
                print(self.score)
            elif shape.shape.distance(x, y) < 40 and shape.shape.shape() != "circle":
                print(shape.shape.distance(x, y) < 40)
                shape.hide()
                self.shapes.remove(shape)
                self.score -= 1
            self.score_text.write_text(f"Score: {self.score}")
    def update_time(self):
        time_left = max(0, int(self.duration - int(time.time() - self.start_time)))
        self.time_text.write_text(f"Time: {time_left}")
        return time_left > 0
    def start(self):
        self.win.listen()
        self.win.onclick(self.on_shape_click)
        while self.update_time():
            self.win.update()
            self.create_shapes()
            self.move_shapes()
            time.sleep(0.1)
        self.win.textinput("Game over!", f"Highest score: {self.score}")
