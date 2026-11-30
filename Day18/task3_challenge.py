# challenge - Dashed line
from turtle import Turtle, Screen

hello_turtle = Turtle()
hello_turtle.shape('turtle')
hello_turtle.color('blue')
for i in range(20):
    hello_turtle.forward(5)
    hello_turtle.penup()
    hello_turtle.forward(5)
    hello_turtle.pendown()






screen = Screen()
screen.exitonclick()