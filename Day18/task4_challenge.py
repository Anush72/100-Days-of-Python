# Drawing a Triangle, square, pentagon, hexagon, heptagon, octagon, nonagon and decagon

from turtle import Turtle,Screen
import random

shape_turtle = Turtle()
colors = ['AliceBlue','AntiqueWhite','CadetBlue1','DarkBlue','DarkSeaGreen','DeepPink','DeepSkyBlue','coral']
def draw_shape(num_side):
    angle = 360 / num_side
    for _ in range(num_side):
        shape_turtle.forward(100)
        shape_turtle.right(angle)
i = 0
for shape_side_n in range(3,11):
    shape_turtle.color(random.choice(colors))
    draw_shape(shape_side_n)
screen = Screen()
screen.exitonclick()
