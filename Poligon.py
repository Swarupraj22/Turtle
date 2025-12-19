import turtle 
turtle.Screen().bgcolor("blue")
turtle.Screen().setup(300,400)
v=turtle.Turtle() 
numofsides=6
sideslength=60
angle=360/numofsides

for i in range(numofsides):
    v.forward(sideslength)
    v.right(angle)

turtle.done()