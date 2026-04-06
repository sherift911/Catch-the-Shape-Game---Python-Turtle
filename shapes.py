from turtle import Turtle
import random

class Shapes(Turtle):

    def __init__(self):
        super().__init__()
        self.random_shape = ["circle", "square", "triangle"]
        self.random_x = (-300, -100, 0, 100, 300)
        self.colors = ["red", "yellow", "blue"]
        self.game_end = "white"
        self.x = random.choice(self.random_shape)
        self.shape(self.x)
        self.color(random.choice(self.colors))
        self.penup()
        self.goto(random.choice(self.random_x), 320)
        

    def move(self):
        self.goto(self.xcor(), self.ycor()-10)
    
    def back(self):
        random_turtle = random.random()
        self.x = random.choice(self.random_shape)
        self.random_shape = ["circle", "square", "triangle"]
        self.random_x = (-300, -100, 0, 100, 300)
        self.colors = ["red", "yellow", "blue"]
        self.game_end = "white"
        self.shape(self.x)
        self.color(random.choice(self.colors))
        self.penup()
        self.goto(random.choice(self.random_x), 320)

        if random_turtle < 0.1:
            self.x = "turtle"
            self.shape(self.x)
            self.color("white")
            
        self.move()

        
