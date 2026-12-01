from turtle import Turtle,Screen


hello = Turtle()
screen = Screen()

def move_forward():
    hello.forward(10)


screen.listen()
# higher order function
screen.onkey(key='space',fun=move_forward)
screen.exitonclick()


