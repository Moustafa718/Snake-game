from turtle import Turtle
import time

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        
        # Position scoreboard at the top of the screen
        self.goto(0, 310)
        self.hideturtle()  # Hide the turtle icon, only show text
        
        self.update_scoreboard()

    def update_scoreboard(self):
        # Display the current score on the screen
        self.write(f"Score: {self.score}", align="center", font=("Arial", 24, "normal"))

    def increase_score(self):
        # Increase score and refresh the displayed text
        self.clear()
        self.score += 1
        self.update_scoreboard()

    def game_over(self):
        # Display a game over message and change background color
        self.screen.bgcolor("darkred")
        self.goto(0, 0)
        self.write(
            f"Game Over \nFinal Score: {self.score}",
            align="center",
            font=("Arial", 24, "normal")
        )
