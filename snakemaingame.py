
from turtle import Screen

from snakeclass import Slithersnake
from snakefood import Food
from snakescoreboard import Scoreboard
from gameclass import Game

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

snake = Slithersnake()
food = Food()
scoreboard = Scoreboard()

game = Game(snake, food, scoreboard, screen)


def restart():
    print("Restart key detected.")
    if not game.game_on:
        snake.reset()
        scoreboard.reset_score()
        game.game_on = True
        game.start()
        screen.update()


screen.listen()

screen.onkey(snake.glid_up, "w")
screen.onkey(snake.glid_down, "s")
screen.onkey(snake.glif_west, "a")
screen.onkey(snake.glif_east, "d")

screen.onkey(restart, "r")

game.start()

screen.mainloop()
