# Михаил на зимней прогулке.

import turtle as t
from math import sin, pi

screen = t.Screen()
screen.setup(800, 540)
screen.title("Михаил на прогулке.")
screen.bgcolor("#BCE1F2")
screen.tracer(0)  # показ только полностью готовых кадров.

# задаём цвета.
FUR = "#D99A57"
EDGE = "#58362C"
CREAM = "#FFE1AE"
DARK = "#382627"


def new_pen():
    pen = t.Turtle(visible=False)
    pen.penup()
    pen.setundobuffer(None)
    return pen


def dot(x, y, radius, color):
    pen.goto(x, y)
    pen.dot(2*radius, color)
    
    
def circle(x, y, radius, color=FUR):
    # два заполненных круга дают тонкую тёмную обводку.
    dot(x, y, radius, EDGE)
    dot(x, y, radius-3, color)
    
    
def line(x1, y1, x2, y2, width, color):
    pen.goto(x1, y1)
    pen.pencolor(color)
    pen.pensize(width)
    pen.pendown()
    pen.goto(x2, y2)
    pen.penup()
    
    
def tree(x, y, size):
    # ёлки (3 яруса веток).
    for i in range(3):
        w = size*(1-0.18*i)
        # снег и зелённые ветки.
        for offset, color in [(0, "#579496"), (12, "#F6FCFF")]:
            pen.color(color)
            pen.goto(x-w, y+offset)
            pen.begin_fill()
            pen.goto(x, y+1.65*w+offset)
            pen.goto(x+w, y+offset)
            pen.end_fill()
        y += size*0.68
        
        
def background():
    dot(234, 187, 42, "#FFF3BF")  # солнце.
    for x, size in [(-354, 96), (-249, 65), (251, 56), (351, 99)]:
        tree(x, -102, size)
    line(-410, -202, 410, -202, 216, "#E4F4FA")
    line(-410, -235, 410, -235, 200, "#FAFDFF")
    
    
def head(x, y, blink):
    for side in (-1, 1):
        circle(x+side*59, y+56, 26)  # уши.
    circle(x, y, 82)
    # рисуем симметрично оба глаза.
    for side in (-1, 1):
        eye = x+side*31
        if blink:
            line(eye-7, y+6, eye+7, y+6, 4, DARK)  # закрытый глаз.
        else:
            dot(eye, y+6, 10, DARK)
            dot(eye-3, y+10, 3, "white")  # открытый глаз.

    dot(x, y-25, 30, CREAM)  # мордочка.
    line(x - 4, y - 15, x + 4, y - 15, 15, DARK)  # нос.
    line(x, y - 18, x, y - 30, 3, DARK)  # вертикальная линия под носом.
    # симметричная улыбка.
    for side in (-1, 1):
        line(x, y - 30, x + side * 7, y - 35, 3, DARK)
        line(x + side * 7, y - 35, x + side * 14, y - 31, 3, DARK)


def bear(start, direction, step, progress, blink):
    # за один шаг поднимается только одна задняя лапа.
    lift = sin(pi*progress)  # в начале и в конце шага 0, в середине 1.
    moving = direction if step % 2 == 0 else -direction
    x = start + direction*20*progress
    y = -58+6*lift
    line(x-66, -164, x+66, -164, 15, "#D5E9F3")  # тень медведя.
    
    for side in (-1, 1):
        # пока одна лапа шагает, другая остаётся на месте.
        foot = start + side*(38+20*(step%2))
        height = 0
        if side == moving:
            foot += direction*40*progress
            height = 20*lift
        circle(foot, -133+height, 32)
        
    circle(x, y, 73)  # туловище.
    dot(x, y-8, 45, CREAM)  # живот.
    for side in (-1, 1):
        # передние лапы слегка покачиваются.
        paw = x+side*80-moving*7*lift
        line(x+side*60, y+29, paw, y-21, 49, EDGE)
        line(x+side*60, y+29, paw, y-21, 43, FUR)
        
    head(x+moving*5*lift, y+117, blink)
    
    
def animate(frame=0):
    pen.clear()
    # каждая снежинка падает вниз и потом снова появляется сверху.
    for i in range(36):
        sx = (i * 193) % 800 - 400  # горизонтальное расположение снежинок.
        start = i * 71  # начальное смещение снежинки.
        speed = 1 + i % 2  # половина снежинок падают в 2 раза быстрее.
        distance = frame * speed  # пройденное расстояние.
        sy = 270 - (start + distance) % 480
        dot(sx, sy, 2 + i % 3, "white")  # 3-им аргументом задаём размер снежинок.
        
    # 12 кадров на шаг, 20 шагов вправо, затем обратно 20.
    step = (frame // 12) % 40
    progress = (frame % 12) / 12
    if step < 20:
        direction = 1
        start = -200 + 20*step
    else:
        direction = -1
        start = 200 - 20*(step-20)
        
    blink = frame % 80 >= 76  # каждые 80 кадров медведь закрывает глаза на 4 кадра.
    bear(start, direction, step, progress, blink)
    screen.update()
    screen.ontimer(lambda: animate(frame + 1), 35)  # следующий вызов функции через 35 мс.
        
    

pen = new_pen()
background()
# второе перо позволяет стирать медведя и снег, сохраняя при этом фон.
pen = new_pen()
animate()
screen.mainloop()