import turtle
from pathlib import Path

screen = turtle.Screen()
screen.setup(900, 700)
screen.title("Солнце")
screen.bgcolor("white")
screen.tracer(0)
turtle.colormode(255)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
border = "#90390b"


def move(x, y):
    """Переместить черепашку без следа."""
    t.penup()
    t.goto(x, y)
    t.pendown()


def rectangle(x, y, width, height, outline, fill):
    # Начинаем с левого нижнего угла.
    move(x, y)
    t.setheading(0)
    t.color(outline, fill)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()


def triangle(a, b, c, fill):
    move(*a)
    t.color(border, fill)
    t.begin_fill()
    t.goto(b)
    t.goto(c)
    t.goto(a)
    t.end_fill()


def filled_circle(x, y, radius, fill):
    move(x, y - radius)
    t.setheading(0)
    t.color(border, fill)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()


# Рисуем градиентный фон
for row in range(26):
    rgb = (30 + row * 8, 180 - row * 6, 220 - row * 4)
    rectangle(-450, 350 - (row + 1) * 27, 900, 27, rgb, rgb)

t.pensize(3)
border = "#90390b"

# 8 лучей солнца
for i in range(8):
    angle = i * 360 / 8

    t.penup()
    t.goto(0, 0)
    t.setheading(angle)
    t.forward(200)

    middle = t.pos()
    t.forward(85)
    tip = t.pos()

    t.goto(middle)
    t.left(90)
    t.forward(40)
    a = t.pos()

    t.backward(80)
    b = t.pos()

    color = "#ffad19" if i % 2 == 0 else "#ff792d"
    triangle(a, tip, b, color)

# рисуем само солнце
filled_circle(0, 0, 180, "#ffe443")

# Сохраняем рисунок
screen.update()
path = Path(__file__).with_suffix(".eps")
screen.getcanvas().postscript(file=str(path), colormode="color")
turtle.done()