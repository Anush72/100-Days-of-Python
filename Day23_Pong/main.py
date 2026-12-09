# importing the libraries

from turtle import Screen
from paddle import Paddle
from ball import Ball
import time

screen = Screen()
screen.setup(width=1000,height=600)
screen.bgcolor('black')
screen.tracer(0)

right_paddle= Paddle(x_axis = 470)
left_paddle = Paddle(x_axis= -470)
ball = Ball(y_speed=2,x_speed=2)
screen.listen()
screen.onkey(fun=right_paddle.move_up,key='Up')
screen.onkey(fun=left_paddle.move_up,key='w')
screen.onkey(fun=right_paddle.move_down,key='Down')
screen.onkey(fun=left_paddle.move_down,key='s')
game_on = True
while game_on:
    ball.move_ball()
    ball.paddle_collision(right_paddle.xcor(),right_paddle.ycor())
    ball.paddle_collision(left_paddle.xcor(),left_paddle.ycor())
    ball.reset_ball()
    screen.update()
    time.sleep(0.01)





screen.exitonclick()