import turtle
import math
import time

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Romantic Heart Drawing")
screen.setup(width=800, height=800)


pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.penup()
pen.color("red")


scale = 25
for t in range(0, 360, 1):
    angle = math.radians(t)
    x = scale * 16 * math.sin(angle)**3
    y = scale * (13*math.cos(angle) - 5*math.cos(2*angle) - 2*math.cos(3*angle) - math.cos(4*angle))
    pen.goto(x, y)
    pen.dot(5)
    time.sleep(0.003)


pen.goto(-25, 0)
pen.color("white")
pen.write("M", font=("Arial", 48, "bold"))

turtle.done()
