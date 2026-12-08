from turtle import Turtle
Y_COORDINATES = 0

class Paddle(Turtle):
    def __init__(self,x_axis):
        self.x_axis = x_axis
        super().__init__()
        self.create_paddle()

    # Creating Paddle
    def create_paddle(self):
        self.shape('square')
        self.speed('fastest')
        self.color('white')
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=3)
        self.goto(x=self.x_axis, y=Y_COORDINATES)

    # Creating Function to Move Up
    def move_up(self):
        new_y = self.ycor() + 30
        self.goto(x=self.x_axis,y = new_y)

    # Creating function to Move Down
    def move_down(self):
        new_y = self.ycor() - 30
        self.goto(x=self.x_axis,y = new_y)

