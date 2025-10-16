import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard


# Screen setup
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

# Object creation
player = Player()
scoreboard = Scoreboard()
car_manager = CarManager()

# Game controls
screen.listen()
screen.onkeypress(player.move, "Up")

# Main game loop
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.generate_car()
    car_manager.move()


    for car in car_manager.cars:
        # Detect collision with car
        if player.distance(car) < 15:
            game_is_on = False
            scoreboard.game_over()

        # Detect car to reset
        if car.xcor() <= -300:
            car_manager.reset_car(car)



    #Detect successful crossing
    if player.ycor() >= 270:
        scoreboard.increase_level()
        car_manager.increase_difficulty()
        player.go_to_start()


screen.exitonclick()
