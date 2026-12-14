from turtle import Turtle
STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

# Creating the player class
class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape('turtle')
        self.goto(x=STARTING_POSITION[0],y= STARTING_POSITION[1])
        self.setheading(90)
    # Move Forward Method
    def move(self):
        self.forward(MOVE_DISTANCE)
    # Method to see if turtle reach the finish point or not
    def finish_line(self):
        if self.ycor() == FINISH_LINE_Y:
            self.goto(x=STARTING_POSITION[0], y=STARTING_POSITION[1])
            return True
        return False


