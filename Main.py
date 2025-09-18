import turtle
import time
from random import randint


turtle.setup(width=800, height=800)
backScreen = turtle.Screen()
backScreen.bgcolor("#8AFAFF")

    # Diğer Turtle nesneleri
ltTurtle = turtle.Turtle()
ltTurtle.shape("turtle")
ltTurtle.color("green")
ltTurtle.shapesize(1.6, 1.6, 1)

text1 = turtle.Turtle()
text1.speed(0)
text1.color("blue")
text1.hideturtle()
text1.penup()
text1.goto(0, 370)
text1.write("Score: ", align="center", font=("Epunda Sans", 16, "bold"))

text2 = turtle.Turtle()
text2.speed(0)
text2.hideturtle()
text2.color("Black")
text2.penup()
text2.goto(x=0, y=340)
x= 1
y = 15

def timeLeft():
    for i in range(15,0,-1):
        text2.write(f"Time: {i} ", align="center", font=("Arial", 16, "bold"))
        time.sleep(1)
        text2.clear()
        if i == 1:
            text2.write(f"Game Over! ", align="center", font=("Arial", 16, "bold"))
            ltTurtle.hideturtle()
            break

def turtleTeleporter():
    width = backScreen.window_width()
    height = backScreen.window_height()
    random_x = randint(-width // 2, width // 2)
    random_y = randint(-height // 2, height // 2)

    ltTurtle.speed(0) # ışık hızının sebebi bu
    ltTurtle.penup()
    ltTurtle.goto(random_x, random_y)

    def clickAndLearn(random_x, random_y):
        global x
        text1.clear()
        text1.write(f"Score: {x} ", align="center", font=("Epunda Sans", 16, "bold"))
        x = x + 1

    ltTurtle.onclick(clickAndLearn)

    # 1000 ms sonra yeniden ışınla
    backScreen.ontimer(turtleTeleporter, 1000)

turtleTeleporter()
timeLeft()

#turtle teleporter çalışır milisaniyleer içinde işini tamamlar sonra timelefte kayar eğer timesleep yoksa timeleft turtleteleporterın müsaade ettiği 1 saniyedei işini tammalar
#sonra geri döner turtlea eğer timesleep varsa bunlar birnevi koordine bir şekilde çalışırlar önce milisaniyeler içinde turtle çalışır sonra milisanyieler içinde timeleft çalışır sonra ikiside bekler 1 saniyelerinin dolmasını
#sonra hemen turtle birdaha başlar çünkü milisaniyeler öncesi de olsa neticede o önce başladı sonra o biter sıra timelefte geçer bizim gözümüz milisaniyeleri ayırt edemez ve sistem koordineymiş gibi algılar
turtle.mainloop()
