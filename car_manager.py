import turtle
import random, time

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(turtle.Turtle):
    def __init__(self, vertical_start):
        super().__init__()
        self.vertical_s = vertical_start
        self.shape("square")
        self.color(random.choice(COLORS))
        self.penup()
        self.shapesize(1,3)
        self.goto(330, self.vertical_s)

    def move_left(self, x_drift):
        self.goto(self.xcor() - x_drift, self.vertical_s)

