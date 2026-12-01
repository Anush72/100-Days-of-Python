# Build Race

# import library
from turtle import Turtle,Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width=500,height=400)
user_bet = screen.textinput(title="Make your bet",prompt="Which turtle will win the race? Enter a color: ")
colors = ["red","orange","yellow","green","blue","purple"]
y_coordinate = -70
turtles = []
for i in range(len(colors)):
    race = Turtle(shape='turtle')
    race.color(colors[i])
    race.penup()
    race.goto(x = -230, y = y_coordinate)
    y_coordinate += 30
    # storing all turtle
    turtles.append(race)
if user_bet:
    is_race_on = True
while is_race_on:
    for turtle in turtles:
        if turtle.xcor() > 220:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner.")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner.")
        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)




screen.exitonclick()