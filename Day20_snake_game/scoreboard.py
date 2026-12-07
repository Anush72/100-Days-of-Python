from turtle import Turtle
ALIGNMENT = "center"
FONT = ('Courier', 22, "normal")
class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.goto(0, 270)
        self.penup()
        self.color('White')
        self.score = 0
        self.update_score()
    def update_score(self):
        self.clear()
        self.write(arg=f"Score: {self.score}", align=ALIGNMENT, font=FONT)
        self.score += 1

    def game_over(self):
        self.goto(x=0,y=0)
        self.write(arg = "Game Over", align=ALIGNMENT, font=FONT)