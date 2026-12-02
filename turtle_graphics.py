import turtle

t = turtle.Turtle()
screen = turtle.Screen()

screen.title("My Graphics Project")
screen.bgcolor("lightblue")
screen.setup(width=800, height=600)

t.color("red")
for i in range (3) :
    t.forward(100)
    t.left(120)

turtle.done()