# import library
from turtle import Turtle,Screen

sketch = Turtle()
screen = Screen()
screen.listen()

# function for forward
def move_forward():
    sketch.forward(30)

# function for backward
def move_backward():
    sketch.back(30)

# function for counter-clockwise
def left():
    sketch.setheading(sketch.heading() + 10)
# Function for clockwise
def right():
    sketch.setheading(sketch.heading() - 10)

# function for clear and set to initial position
def clear():
    sketch.home()
    sketch.clear()


screen.onkey(key='w',fun = move_forward)
screen.onkey(key='s',fun = move_backward)
screen.onkey(key='a',fun=left)
screen.onkey(key='d',fun=right)
screen.onkey(key='c',fun=clear)
screen.exitonclick()