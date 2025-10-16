from turtle import Turtle


STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

class Player(Turtle):
    """
    Represents the player-controlled turtle.
    The goal is to move upward to reach the finish line while avoiding cars.
    """
    def __init__(self):
        """Initialize the player turtle at the starting position."""
        super().__init__()
        self.shape("turtle")
        self.shapesize(stretch_wid=0.8, stretch_len=0.8)
        self.color("black")
        self.penup()
        self.setheading(90)
        self.goto(STARTING_POSITION)

    def move(self):
        """Move the player forward by a fixed distance."""
        self.forward(MOVE_DISTANCE)

    def go_to_start(self):
        """Reset the player to the starting position."""
        self.goto(STARTING_POSITION)
