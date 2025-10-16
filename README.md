# TurtleCrossing

A simple arcade-style game. Built with Python’s `turtle` graphics module, 
the player controls a small turtle that must cross a busy road while avoiding cars.  
Each successful crossing increases the level and makes the cars move faster.

## Installation guide

This project requires no external dependencies.  
It runs entirely with Python’s standard library.

1. Make sure you have **Python 3.6 or higher** installed.  
2. Download the **TurtleCrossing** project.  
3. Open a terminal (or command prompt) and navigate to the project folder.  
4. Run the script: `python .\theturtlecrossing\main.py`

## Usage guide

After launching the game, a turtle appears at the bottom of the screen.  
Use the **Up Arrow** key to move the turtle forward and try to reach the top of the screen without getting hit by a car.

### Gameplay
- Cars of random colors move horizontally across the screen.  
- Each time the player reaches the top, the level increases and the car speed rises.  
- If the turtle collides with a car, the game ends and a **GAME OVER** message is displayed.  
- The current level is shown in the upper-left corner of the screen.

![img.png](images/img.png)

## License

This project is licensed under the **MIT License** — see the LICENSE file for details.
