import turtle, time

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("turtle")
        self.goto(STARTING_POSITION)
        self.setheading(90)

    def move(self):
        self.goto(0, self.ycor() + MOVE_DISTANCE)

    def collision(self, bar):
        if self.distance(bar) < 20:
            return True
