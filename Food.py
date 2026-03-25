from turtle import Turtle
import random


class Food(Turtle):


    def __init__(self):

        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(0.5 , 0.5)
        self.speed("fastest")
        self.color("yellow")
        self.refresh()
    def refresh(self):
        x_axix=random.randint(-280,280)
        y_axix=random.randint(-280,280)
        self.goto(x_axix, y_axix)