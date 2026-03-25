from turtle import Turtle
ALLIN ="Center"
FONT=("Courier ", 12 , "normal")
class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("White")
        self.hideturtle()
        self.penup()
        self.goto(0 , 280)
        with open ("Data.txt") as data:
           self.highscoree= int (data.read())
        self.scoree = 0
        self.update_score()
    def update_score(self):
        self.clear()
        self.write(f"Your Score:{self.scoree}  High Score:{self.highscoree}" , align= ALLIN, font=FONT)
    def highscore(self):
        if self.scoree > self.highscoree:
            self.highscoree = self.scoree
            with open ("Data.txt", mode="w") as data:
                data.write(f"{self.highscoree}")

        self.scoree = 0
        self.update_score()
    def counter(self) :
        self.scoree+=1
        self.update_score()