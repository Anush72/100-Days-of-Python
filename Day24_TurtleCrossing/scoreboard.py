from  turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
            super().__init__()
            self.y_axis = 250
            self.hideturtle()
            self.level = 1
            self.color('Black')
            self.penup()
            self.goto(x=-280,y=260)
            self.update_level()

    def update_level(self):
        self.clear()
        self.write(arg=f"Level {self.level}", font=FONT)

    def increase_level(self):
        self.level += 1
        self.update_level()

    def game_over(self):
        self.goto(0,0)
        self.write(arg='Game Over',font=FONT)
