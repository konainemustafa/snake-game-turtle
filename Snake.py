STARTING_POSITION =[(0,0),(-20,0),(-40,0)]
MOVE_DISTANCE=(20)
UP=90
DOWN=270
LEFT=180
RIGHT=0
from turtle import Turtle, Screen
class Snake:
    def __init__(self):
        self.all_turtles = []
        self.creat_snake()
        self.head= self.all_turtles[0]
    def creat_snake(self):
        for positions in STARTING_POSITION:
            self.add_turtle(positions)
    
    def add_turtle(self , positions):
        jon= Turtle("square")
        jon.penup()
        jon.color("white")
        jon.goto(positions)
        self.all_turtles.append(jon)

    def extend(self):
        self.add_turtle(self.all_turtles[-1].position())

    def reset(self):
        for turtles in self.all_turtles:
            turtles.goto(1000,1000)

        self . all_turtles.clear()
        self.creat_snake()
        self.head= self.all_turtles[0]
        

    def move(self):
        for turtle in range(len(self.all_turtles)-1 , 0 , -1):
            new_x= self.all_turtles[turtle-1].xcor()
            new_y= self.all_turtles[turtle-1].ycor()
            self.all_turtles[turtle].goto(new_x,new_y)
        self.all_turtles[0].forward(MOVE_DISTANCE)


    def up(self):
        if self.all_turtles[0].heading() != DOWN:
            self.all_turtles[0].setheading(UP)



    def down(self):
        if self.all_turtles[0].heading() != UP:
            self.all_turtles[0].setheading(DOWN)



    def right(self):
        if self.all_turtles[0].heading() != LEFT:
            self.all_turtles[0].setheading(RIGHT)



    def left(self):
        if self.all_turtles[0].heading() != RIGHT:
            self.all_turtles[0].setheading(LEFT)


