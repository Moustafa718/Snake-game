from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")      # Food shape
        self.shapesize(0.5)       # Make the food smaller
        self.color("red")         # Food color
        self.penup()              # Prevent drawing
        self.appear()             # Place food at a random location

    def appear(self):
        # Generate a random position within the game boundaries
        random_x = random.randint(-370, 370)
        random_y = random.randint(-330, 330)
        self.goto(random_x, random_y)
