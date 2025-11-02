# Drawing a square
import turtle
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(300,400)
polygon = turtle.Turtle()
for i in range(4):
    polygon.forward(100)
    polygon.right(90)
turtle.done