import turtle

screen = turtle.Screen()
screen.bgcolor("dark grey")
screen.title("Colourful Spiral Pinwheel")

artist = turtle.Turtle()
artist.speed("fastest")


colours = ["red", "orange", "yellow", "lime", "cyan", "blue", "magenta"]

for i in range(60):
    artist.color(colours[i % len(colours)])
    artist.begin_fill()

    for _ in range(3):
        artist.forward(25)
        artist.left(120)

    artist.end_fill()

    artist.penup()
    artist.forward(i * 1.5)
    artist.pendown()
    artist.right(15)

artist.penup()
artist.goto(0, -18)
artist.pendown()

artist.color("white")
artist.begin_fill()
artist.end_fill()

turtle.done()