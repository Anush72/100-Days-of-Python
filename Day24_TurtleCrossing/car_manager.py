import random
from turtle import Turtle
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 2


class CarManager():
    def __init__(self):
        self.cars = []
        self.initial_movement = STARTING_MOVE_DISTANCE
        self.increment = 10
    # method to generate car
    def generate_cars(self):
        if random.randint(1, 4) == 1:
            x = 300
            y = random.randint(-260, 260)

            for car in self.cars:
                if car.distance(x, y) < 50:
                    return

            car = Turtle("square")
            car.setheading(180)
            car.penup()
            car.shapesize(stretch_wid=1, stretch_len=2)
            car.color(random.choice(COLORS))
            car.goto(x, y)
            self.cars.append(car)
    # Move car
    def move_car(self):
        for car in self.cars:
                car.forward(self.initial_movement)


    # method to detect the collision of cars with player
    def detect_collision(self,player):
        for car in self.cars:
            x_difference = abs(car.xcor()- player.xcor())
            y_difference = abs(car.ycor() - player.ycor())
            if x_difference < 30 and y_difference < 20:
                return True
        return  False

    # increase the speed when level is up
    def increase_speed(self):
        self.initial_movement += self.increment



