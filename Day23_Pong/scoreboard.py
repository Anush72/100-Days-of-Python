from turtle import Turtle
ALIGNMENT = "center"
FONT = ('Courier', 30, "normal")
class Scoreboard(Turtle):
    def __init__(self, x_axis):
        super().__init__()
        self.x_axis = x_axis
        self.y_axis = 250
        self.hideturtle()
        self.score = 0
        self.color('white')
        self.penup()
        self.goto(self.x_axis,self.y_axis)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(arg=f"{self.score}", align=ALIGNMENT, font=FONT)

    def increase_score(self):
        self.score += 1
        self.update_score()
