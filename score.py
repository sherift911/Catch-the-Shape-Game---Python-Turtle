from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.score = 0
        self.goto(0,250)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"score: {self.score}", align="center", font=("Arial",24,"bold"))

    def circle(self):
        self.score += 1
        self.update_score()

    def square(self):
        self.score += 2  
        self.update_score()

    def triangle(self):
        self.score = 0
        self.update_score() 

    def game_over(self):
        self.shape("turtle")
        self.color("white")
        self.penup()
        self.hideturtle()
        self.screen.bgcolor("red")
        self.goto(0,0)
        self.write(f"GAME OVER", align="center", font=("Arial",24,"bold"))


    


    