from turtle import Turtle, Screen
from food import Food
from snake import Snake
from scoreboard import Scoreboard
import time

# Create the main game window
window = Screen()
window.setup(width=800, height=700)   # Window size
window.bgcolor("black")               # Background color
window.title("Snake Game")            # Window title
window.tracer(0)                      # Disable automatic updates for smoother animation

# Create game objects
snake = Snake()
food = Food()
score = Scoreboard()

# Main game loop
game_on = True
while game_on:
    snake.move()        # Move the snake forward
    window.update()     # Refresh the screen manually
    time.sleep(0.1)     # Control game speed

    # Keyboard controls
    window.listen()
    window.onkey(snake.up, "Up")
    window.onkey(snake.down, "Down")
    window.onkey(snake.right, "Right")
    window.onkey(snake.left, "Left")

    # Detect collision with food
    if snake.head.distance(food) < 15:
        food.appear()       # Move food to a new random location
        snake.extend()      # Add a new segment to the snake
        score.increase_score()

    # Detect collision with walls
    if snake.head.xcor() >= 385 or snake.head.xcor() <= -385 or snake.head.ycor() >= 325 or snake.head.ycor() <= -325:
        game_on = False
        score.game_over()

    # Detect collision with the snake's own body
    for segment in snake.turtles[:-1]:
        if snake.head.distance(segment) < 10:
            game_on = False
            score.game_over()

# Close window on click
window.exitonclick()
