
from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self):
        super().__init__()

        self.penup()
        self.hideturtle()
        self.shape("circle")
        self.color("white")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.showturtle()

    def relocate_food(self, segment_parts):
        valid_pos = False

        while not valid_pos:
            food_horizon = random.randrange(-360, 361, 20)
            food_vertical = random.randrange(-260, 261, 20)

            feast_pos = (food_horizon, food_vertical)

            all_pos = []

            for segment in segment_parts:
                all_pos.append(segment.position())

            if feast_pos not in all_pos:
                valid_pos = True
                self.goto(feast_pos)
        