import turtle

FONT = ("Courier", 24, "normal")

class Scoreboard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.ht()
        self.penup()
        self.level = 0

    def level_up(self):
        self.clear()
        self.goto(-80, 250)
        self.write(f"Level :{self.level}", font=FONT)
        self.level += 1

    def game_over(self):
        self.goto(-80, 0)
        self.write(f"Game Over", font=FONT)
