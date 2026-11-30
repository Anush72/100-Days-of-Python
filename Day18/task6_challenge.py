# Drawing Spirograph
import turtle
import random
turtle.colormode(255)


spirograph_turtle = turtle.Turtle()
spirograph_turtle.speed('fastest')
r = 100
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color_tuple = (r,g,b)
    return color_tuple
for i in range(100):
    spirograph_turtle.color(random_color())
    spirograph_turtle.circle(r)
    spirograph_turtle.left(10)