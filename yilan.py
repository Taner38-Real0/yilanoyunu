import random
import turtle
Puan= 0


def yeme():
    global Puan
    if yilan.distance(yem)<20:
        x = random.randint(-290,290)
        y = random.randint(-290,290)
        Puan= Puan+10
        yem.up()
        yem.goto(x,y)
        yem.down()
        ekran.update()
def yukari():
    yeme()
    y=yilan.ycor()
    x=yilan.xcor()
    yilan.up()
    yilan.goto(x,y+20)
    yilan.down()
    ekran.update()
def asagi():
    yeme()
    y=yilan.ycor()
    x=yilan.xcor()
    yilan.up()
    yilan.goto(x,y-20)
    yilan.down()
    ekran.update()
def sag():
    yeme()
    y=yilan.ycor()
    x=yilan.xcor()
    yilan.up()
    yilan.goto(x+20,y)
    yilan.down()
    ekran.update()
def sol():
    yeme()
    y=yilan.ycor()
    x=yilan.xcor()
    yilan.up()
    yilan.goto(x-20,y)
    yilan.down()
    ekran.update()



ekran=turtle.Screen()
ekran.bgcolor("white")
ekran.setup(600,600)
ekran.tracer(0)

yilan=turtle.Turtle()
yilan.color("green")
yilan.shape("square")
yilan.pensize(20)

yem=turtle.Turtle()
yem.color("red")
yem.shape("circle")
yem.pensize(20)
yem.up()
yem.goto(0,200)
yem.down()

ekran.listen()
ekran.onkeypress(yukari,"Up")
ekran.update()
ekran.onkeypress(asagi,"Down")
ekran.update()
ekran.onkeypress(sag,"Right")
ekran.update()
ekran.onkeypress(sol,"Left")
ekran.update()



turtle.up()
turtle.goto(-280,280)
turtle.down()
turtle.write("Puan")
turtle.write(Puan)


turtle.done()


