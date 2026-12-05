import turtle

screen = turtle.Screen()
screen.title("Neon Mandala")
screen.bgcolor("light blue")

board = turtle.Turtle()
board.speed("fastest")

colors = ["orange", "blue", "pink", "green", "grey", "purple", "black"]
for i in range(80):
    board.color(colors[i% len(colors)])
    board.width(2)
    board.forward(i*2)
    board.right(91)

board.penup()
board.goto(0,0)
board.pendown()
board.color("gold","blue")
board.begin_fill()
for i in range(5):
    board.forward(130)
    board.right(144)
board.end_fill()

board.penup()
board.goto(0,80)
board.pendown()
pen_colors = ["red", "yellow", "orange", "green"]
for i in range(35):
    board.color(pen_colors[i% len(pen_colors)],pen_colors[(i*2)% len(pen_colors)])
    board.begin_fill()
    for j in range(4):
        board.forward(55)
        board.right(90)
    board.end_fill()
    board.right(90)
turtle.done()

