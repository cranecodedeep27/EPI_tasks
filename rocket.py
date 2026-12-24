import turtle
from pathlib import Path

screen = turtle.Screen()
screen.setup(900, 700)
screen.title("Ракета")
screen.bgcolor("white")
screen.tracer(0)
turtle.colormode(255)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()


def move(x, y):
    """Черепашка перемещается без следа."""
    t.penup()
    t.goto(x, y)
    t.pendown()
    
    
    
def rectangle(x, y, width, height, outline, fill):
    """Начинаем с левого нижнего угла."""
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
    
    
def tringle(a, b, c, fill):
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
    
    
# сначала рисуем фон. 26 полос полностью закрывают окно.
for row in range(26):
    rgb = (30 + row * 8, 180 - row * 6, 220 - row * 4)
    rectangle(-450, 350 - (row + 1) * 27, 900, 27, rgb, rgb)
    
t.pensize(3)
border = "#172447"

# боковые крылья
tringle((-100, -280), (-250, -192), (-100, -104), "#ff654a")
tringle((100, -280), (250, -192), (100, -104), "#ff654a")

# корпус и нос ракеты
rectangle(-100, -280, 200, 380, border, "#e5f4ff")
tringle((-100, 100), (0, 280), (100, 100), "#ff3754")

# 3 иллюминатора
for y in (20, -90, -200):
    filled_circle(0, y, 44, "#37cdeb")
    
# Сохраняем рисунок рядом с программой и оставляем окно открытым
screen.update()
path = Path(__file__).with_suffix(".eps")
screen.getcanvas().postscript(file=str(path), colormode="color")
turtle.done()