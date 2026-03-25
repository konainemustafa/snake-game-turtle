from turtle import  Screen
import time
from Snake import Snake
from Food import Food
from Scorebord import ScoreBoard
screen = Screen()
screen.setup(600 , 600)
screen.bgcolor('black')
screen.title("Hello ")
screen.tracer(0)
snake= Snake()
food = Food()
scoreboard = ScoreBoard()
screen.listen()
screen.onkey(snake.up,"w")
screen.onkey(snake.down,"s")
screen.onkey(snake.right,"d")
screen.onkey(snake.left,"a")
game =True
while game:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if snake.head.distance(food) <15:
        food.refresh()
        snake.extend()
        scoreboard.counter()
    if snake.head.xcor()>290 or snake.head.xcor()<-290 or snake.head.ycor()>290 or snake.head.ycor()<-290 :
        scoreboard.highscore()

        scoreboard.update_score()
        snake.reset()
    for segment in snake.all_turtles[1:]:
        if snake.head.distance(segment) < 5:
            scoreboard.highscore()

            scoreboard.update_score()
            snake.reset()


screen.exitonclick()