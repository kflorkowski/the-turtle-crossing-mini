from turtle import Turtle
from random import choice, randint


COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 5

class CarManager:
    """
    Manages the cars that appear and move across the screen.
    Handles car generation, movement, and increasing difficulty.
    """
    def __init__(self):
        """Initialize car list and movement speed."""
        self.cars = []
        self.car_movement = STARTING_MOVE_DISTANCE
        self.add_more_cars = True

    def generate_car(self):
        """Randomly create a new car and place it on the right side of the screen."""
        random_chance = randint(1,6)
        if random_chance == 1 and self.add_more_cars:
            new_car = Turtle("square")
            new_car.color(choice(COLORS))
            new_car.penup()
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            random_y = randint(-250, 250)
            new_car.goto(x=300, y=random_y)
            new_car.setheading(180)
            self.cars.append(new_car)

    def reset_car(self, car):
        """
        Move a car back to the right side of the screen once it exits on the left.
        Used to recycle car objects instead of constantly creating new ones.
        """
        new_random_y = randint(-250, 250)
        self.add_more_cars = False
        car.goto(x=300, y=new_random_y)

    def move(self):
        """Move all cars across the screen at the current speed."""
        for car in self.cars:
            car.forward(self.car_movement)

    def increase_difficulty(self):
        """Increase car movement speed with each level."""
        self.car_movement += MOVE_INCREMENT
