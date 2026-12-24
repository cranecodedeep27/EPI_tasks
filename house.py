import turtle
from tkinter import TclError
from pathlib import Path

screen = turtle.Screen()
screen.setup(900, 700)
screen.title("Дом")
screen.bgcolor("white")
turtle.colormode(255)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
border = "#392346"  # Цвет контура дома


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
    
    
# cначала рисуем фон. 26 полос полностью закрывают окно.
for row in range(26):
    rgb = (30 + row * 8, 180 - row * 6, 220 - row * 4)
    rectangle(-450, 350 - (row + 1) * 27, 900, 27, rgb, rgb)

t.pensize(3)

# cтены основного дома и пристройки
rectangle(-208, -267, 285, 297, border, "#ffe19c")
rectangle(77, -267, 129, 174, border, "#ffaf76")

# две треугольные крыши
triangle((-241, 30), (-61, 270), (119, 30), "#e93954")
triangle((77, -93), (141, -9), (206, -93), "#bb3659")

# дверь с круглой ручкой
rectangle(-187, -267, 90, 174, border, "#198785")
filled_circle(-113, -177, 6, "#ffcf42")


# Большое окно и два маленьких окна на пристройке
rectangle(-49, -153, 90, 138, border, "#9ceaff")
for y in (-147, -189):
    rectangle(98, y, 84, 30, border, "#c8f6ff")

# Сохраняем рисунок рядом с программой и оставляем окно открытым.
screen.update()
try:
    path = Path(__file__).with_suffix(".eps")
    screen.getcanvas().postscript(file=str(path), colormode="color")
except (OSError, TclError) as error:
    print("Не удалось сохранить рисунок в EPS.", error)

turtle.done()