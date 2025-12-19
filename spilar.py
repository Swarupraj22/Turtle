import turtle
turtle.Screen().bgcolor("light blue")
v=turtle.Turtle()
size=0
while True:
    for i in range(4):
        v.fd(size+1)
        v.left(90)
        size=size-5
    size=size+1