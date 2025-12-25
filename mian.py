from turtle import Turtle ,Screen
import random
tummy1 =Turtle()
tummy2=Turtle()
tummy3=Turtle()
tummy4=Turtle()
my_Screen = Screen()
my_Screen.setup(800,600)
tummy1.penup()
tummy2.penup()
tummy3.penup()
tummy4.penup()
tummy1.color("coral1")
tummy2.color("coral2")
tummy3.color("coral3")
tummy4.color("coral4")
tummy1.goto(-300,-60)
tummy2.goto(-300,-30)
tummy3.goto(-300,30)
tummy4.goto(-300,60)
def start_forward(tum):
    tum.forward(random.randrange(10,40))
ansewr = my_Screen.textinput("gass ", " what s your gass ?")
end_game = True
while range(end_game):
    if tummy1.pos() >=(350.0,-60.0) :
        print("the coral1 is win")
        if ansewr=="tummy1":
            print("you win ")
        else:
            print("you lose ")
        end_game = False
    elif tummy2.pos() >= (350.0,-30.0):
        print("the coral2 is win")
        if ansewr=="tummy2":
            print("you win ")
        else:
            print("you lose ")
        end_game = False
    elif tummy3.pos() >= (350.0,30.0):
        print("the coral3 is win")
        if ansewr=="tummy3":
            print("you win ")
        else:
            print("you lose ")
        end_game = False
    elif tummy4.pos() >= (350.0 ,60.0):
        print("the coral4 is win")
        if ansewr=="tummy4":
            print("you win ")
        else:
            print("you lose ")
        end_game = False
    start_forward(tummy1)
    start_forward(tummy2)
    start_forward(tummy3)
    start_forward(tummy4)
my_Screen.exitonclick()
