from turtle import Turtle


FONT = ("Courier", 24, "normal")

class Scoreboard(Turtle):
    """
    Displays the current game level and shows a game over message when the player loses.
    """
    def __init__(self):
        """Initialize scoreboard with level 1 and position."""
        super().__init__()
        self.hideturtle()
        self.penup()
        self.goto(x=-290, y=260)
        self.level = 1
        self.update_level()

    def update_level(self):
        """Update the displayed level on the screen."""
        self.clear()
        self.write(f"Level: {self.level}", font=FONT)

    def increase_level(self):
        """Increase the level and update the display."""
        self.level += 1
        self.update_level()

    def game_over(self):
        """Display a GAME OVER message in the center of the screen."""
        self.home()
        self.write("GAME OVER!", font=FONT, align="center")
