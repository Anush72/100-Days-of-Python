# importing the libraries

from turtle import Screen
from paddle import Paddle
import time

screen = Screen()
screen.setup(width=600,height=600)
screen.bgcolor('black')
screen.tracer(0)

right_paddle= Paddle(x_axis = 270)
left_paddle = Paddle(x_axis= -270)
screen.listen()
screen.onkey(fun=right_paddle.move_up,key='Up')
screen.onkey(fun=left_paddle.move_up,key='w')
screen.onkey(fun=right_paddle.move_down,key='Down')
screen.onkey(fun=left_paddle.move_down,key='s')
game_on = True
while game_on:
    screen.update()
    time.sleep(0.01)



# screen.onkey(fun=move_up,key='Up')


screen.exitonclick()