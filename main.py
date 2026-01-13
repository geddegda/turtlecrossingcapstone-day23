import time, random
from turtle import Screen
from player import Player
from car_manager import CarManager 
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

main_player = Player()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(main_player.move, "Up")
screen.update()

car_list = []
i = 0
game_on = True
speed = 6

while game_on:
    time.sleep(0.1)
    if i%speed == 0:
        car_list.append(CarManager(random.randrange(-250, 250, 20)))
    for car in car_list:
        car.move_left(15)
        if main_player.collision(car):
            scoreboard.game_over()
            game_on = False
    if main_player.ycor() > 280:
        scoreboard.level_up()
        speed -= 1
        main_player.goto(0, -280)


    screen.update()
    i += 1

screen.exitonclick()
