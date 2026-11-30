# Challenge - Random Walk
import turtle
from turtle import Turtle
import random

angle = [0,90,180,270]
random_turtle = Turtle()
turtle.colormode(255)
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color_tuple = (r,g,b)
    return color_tuple

random_turtle.speed('fastest')
for i in range(200):
    random_turtle.color(random_color())
    random_turtle.pensize(15)
    random_turtle.forward(30)
    random_turtle.setheading(random.choice(angle))



