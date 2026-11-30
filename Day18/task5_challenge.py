# Challenge - Random Walk

from turtle import Turtle, Screen
import random

colors = ["red", "green", "blue", "yellow", "cyan", "magenta"]
angle = [0,90,180.270]
random_turtle = Turtle()
for i in range(200):
    random_turtle.color(random.choice(colors))
    random_turtle.pen(pensize= 10)
    random_turtle.forward(30)
    random_turtle.setheading(random.choice(angle))

screen = Screen()
screen.exitonclick()

