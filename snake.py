from turtle import Turtle, Screen

class Snake():
    def __init__(self):
        # List that stores all snake segments 
        self.turtles = []

        # Initial starting positions for the first three segments
        self.positoin = [(-40, 0), (-20, 0), (0, 0)]

        # Build the initial snake body
        self.creat_snake()

        # The last segment in the list is considered the head
        self.head = self.turtles[-1]

    def creat_snake(self):
        # Create a turtle segment for each starting position
        for i in range(len(self.positoin)):
            new_turtle = Turtle("square")   # Square shape for classic snake look
            new_turtle.color("white")       # Snake color
            new_turtle.penup()              # Prevent drawing lines
            new_turtle.goto(self.positoin[i])  # Move segment to its starting position
            self.turtles.append(new_turtle)    # Add segment to the snake list

    def move(self):
        # Move each segment to the position of the segment in front of it
        for i in range(len(self.turtles) - 1):
            self.turtles[i].goto(self.turtles[i + 1].pos())

        # Move the head forward by a fixed step size
        self.head.forward(20)

    def extend(self):
        # Add a new segment to the snake when it eats food
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()

        # Insert at the beginning so it follows the body naturally
        self.turtles.insert(0, new_segment)

    # Direction controls — change the heading of the snake's head
    def up(self):
        self.head.setheading(90)

    def down(self):
        self.head.setheading(270)

    def right(self):
        self.head.setheading(0)

    def left(self):
        self.head.setheading(180)
