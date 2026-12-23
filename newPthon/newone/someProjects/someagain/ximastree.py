import turtle
import random
import math
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(2)
light=turtle.Turtle()
light.hideturtle()
light.speed(0)
light.penup()

snow=turtle.Turtle()
snow.hideturtle()
snow.speed(0)
snow.penup()

def plolygon(point,color):
    pen.penup()
    pen.goto(point[0])
    pen.pendown()
    pen.fillcolor(color)
    pen.begin_fill()
    for points in point-1:
        pen.goto(point)
        pen.goto(point[0])
        pen.end_fill()

def circle(x,y,r,color):
    pen.penup()
    pen.goto(x,y-r)
    pen.pendown()
    pen.fillcolor(color)
    pen.begin_fill()
    pen.circle(r)
    pen.end_fill()


