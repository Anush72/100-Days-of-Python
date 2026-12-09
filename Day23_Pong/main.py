# importing the libraries

from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=1000,height=600)
screen.bgcolor('black')
screen.tracer(0)

# Two Paddle
right_paddle= Paddle(x_axis = 470)
left_paddle = Paddle(x_axis= -470)

# Ball
ball = Ball(y_speed=2,x_speed=2)



# key Movement
screen.listen()
screen.onkey(fun=right_paddle.move_up,key='Up')
screen.onkey(fun=left_paddle.move_up,key='w')
screen.onkey(fun=right_paddle.move_down,key='Down')
screen.onkey(fun=left_paddle.move_down,key='s')
# Scoreboard
right_score = Scoreboard(x_axis=250)
left_score = Scoreboard(x_axis=-250)
game_on = True
while game_on:
    screen.update()
    time.sleep(0.01)
    ball.move_ball()
    ball.paddle_collision(right_paddle.xcor(),right_paddle.ycor())
    ball.paddle_collision(left_paddle.xcor(),left_paddle.ycor())
    # Condition checking for scoring
    if ball.xcor() < -480:
        right_score.increase_score()
    elif ball.xcor() > 480:
        left_score.increase_score()
    ball.reset_ball()






screen.exitonclick()