class Game:
    def __init__(self, snake, food, scoreboard, screen):
        self.snake = snake
        self.food = food
        self.scoreboard = scoreboard
        self.screen = screen

        self.game_on = True

    def eval_collision(self):
        head = self.snake.segment_parts[0]

        head_x = head.xcor()
        head_y = head.ycor()

        # Wall collision
        if head_x >= 380 or head_x <= -380:
            return True

        if head_y >= 280 or head_y <= -280:
            return True

        # Snake body collision
        for segment in self.snake.segment_parts[1:]:
            if head.distance(segment) < 15:
                return True

        return False

    def food_collision(self, aux_tail):
        head = self.snake.segment_parts[0]

        if head.distance(self.food) < 15:
            self.scoreboard.increase_score()
            self.snake.extend_snake(aux_tail)

            self.food.relocate_food(
                self.snake.segment_parts
            )

    def game_over(self):
        self.game_on = False

        self.scoreboard.update_highscore()
        self.scoreboard.game_over()

    def game_loop(self):
        if not self.game_on:
            return

        aux_tail = self.snake.move_snake()

        if self.eval_collision():
            self.game_over()
        else:
            self.food_collision(aux_tail)

        self.screen.update()

        if self.game_on:
            self.screen.ontimer(self.game_loop, 100)

    def start(self):
        self.food.relocate_food(self.snake.segment_parts)
        self.screen.ontimer(self.game_loop, 100)