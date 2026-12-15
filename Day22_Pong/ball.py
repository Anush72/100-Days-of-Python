from turtle import Turtle

class Ball(Turtle):

    def __init__(self,y_speed,x_speed):
        self.y_speed = y_speed
        self.x_speed = x_speed
        super().__init__()
        self.shape('circle')
        self.color('white')
        self.penup()
        self.shapesize(stretch_wid=0.5,stretch_len=0.5)
    # making ball movement
    def move_ball(self):
        # Moving the ball diagonally
        self.setx(self.xcor() + self.x_speed)
        self.sety(self.ycor() + self.y_speed)
        if self.ycor() > 280 or self.ycor() <-280:
            self.y_speed *= -1

    # if ball hit with paddle ( left and right)
    def paddle_collision(self,paddle_x,paddle_y):
        # for right paddle
        if paddle_x > 0 :
            if self.xcor() >= paddle_x - 10 and paddle_y - 30 <=self.ycor()<=paddle_y + 30:
                self.x_speed *= -1
        # for left paddle
        if paddle_x < 0:
            if self.xcor() <= paddle_x + 10 and paddle_y - 30 <=self.ycor()<=paddle_y + 30:
                self.x_speed *= -1

    # if ball goes of the horizontal bar reset the game to center

    def reset_ball(self):
        if self.xcor() > 480 or self.xcor() < -480:
            self.goto(0,0)
            self.x_speed *= -1
