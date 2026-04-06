from turtle import Turtle, Screen
import random
import time
from paddle import Paddle
from shapes import Shapes
from score import Scoreboard
screen = Screen()
paddle = Paddle((0,-250))
score = Scoreboard()
shape = Shapes()

screen.tracer(0)
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.listen()
screen.onkey(paddle.right_move, "Right")
screen.onkey(paddle.left_move, "Left")


default_time = 0.1
game_on = True
while game_on:
    shape.move()
    screen.update()
    time.sleep(default_time)

    if shape.ycor() < -350:
        default_time = 0.1
        shape.back()

    if (shape.distance(paddle) < 50 and shape.ycor() > -350):

        default_time *= 0.7

        if shape.x == "circle":
            score.circle()
            shape.back() 

        elif shape.x == "square":
            score.square()
            shape.back() 

        elif shape.x == "triangle":
            score.triangle() 
            shape.back() 

        elif shape.x == "turtle":
            game_on = False 
            score.game_over()
            

        else:
            game_on = False 









screen.exitonclick()