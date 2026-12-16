from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 12, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()

        self.score = 0
        self.high_score = 0

        self.hideturtle()
        self.penup()
        self.goto(0, 260)
        self.color("white")

        self.read_highscore()
        self.update_scoreboard()

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(0, 260)
        self.write(
            f"Score: {self.score}  High Score: {self.high_score}",
            align=ALIGNMENT,
            font=FONT
        )

    def read_highscore(self):
        try:
            with open("data.txt", "r") as file:
                self.high_score = int(file.read())
        except FileNotFoundError:
            self.high_score = 0

    def update_highscore(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_highscore()

    def save_highscore(self):
        with open("data.txt", "w") as file:
            file.write(str(self.high_score))
        
    def reset_score(self):
        self.score = 0
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align=ALIGNMENT, font=FONT)

    
    