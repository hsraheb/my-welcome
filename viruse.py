import turtle

a = 0
b = 0
turtle.bgcolor("black")
turtle.speed(0)
turtle.pencolor("green")
turtle.penup()
turtle.goto(0, 190)
turtle.pendown()
turtle.title("raheb, viruse")

while True:
    turtle.forward(a)
    turtle.right(b)
    a += 3
    b += 1
    if b == 190:
        turtle.exitonclick()
    

