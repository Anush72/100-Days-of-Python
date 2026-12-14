import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.listen()
screen.tracer(0)
scoreboard = Scoreboard()
player = Player()
car_manager = CarManager()
screen.onkey(fun=player.move, key='Up')


game_is_on = True
while game_is_on:
    car_manager.generate_cars()
    car_manager.move_car()
    if player.finish_line():
        scoreboard.increase_level()
        car_manager.increase_speed()
    if car_manager.detect_collision(player):
        game_is_on = False
        scoreboard.game_over()
    time.sleep(0.1)
    screen.update()

screen.exitonclick()