import turtle

t = turtle.Turtle()
t.speed(0)


def draw_road():
    t.penup()
    t.goto(-380, -200)
    t.setheading(0)
    t.pendown()
    t.fillcolor("yellow")
    t.begin_fill()
    t.forward(760)
    t.left(90)
    t.forward(80)
    t.left(90)
    t.forward(760)
    t.left(90)
    t.forward(80)
    t.end_fill()


def draw_tree(x, y, color):
    # 나무 기둥
    t.penup()
    t.goto(x - 12, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor("saddlebrown")
    t.begin_fill()
    t.forward(24)
    t.left(90)
    t.forward(60)
    t.left(90)
    t.forward(24)
    t.left(90)
    t.forward(60)
    t.end_fill()

    # 아래 세모 잎
    t.penup()
    t.goto(x - 45, y + 60)
    t.setheading(0)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.forward(90)
    t.left(120)
    t.forward(90)
    t.left(120)
    t.forward(90)
    t.end_fill()

    # 위 세모 잎
    t.penup()
    t.goto(x - 35, y + 105)
    t.setheading(0)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.forward(70)
    t.left(120)
    t.forward(70)
    t.left(120)
    t.forward(70)
    t.end_fill()


def draw_house(x, y, wall_color, roof_color):
    # 벽
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor(wall_color)
    t.begin_fill()
    t.forward(90)
    t.left(90)
    t.forward(90)
    t.left(90)
    t.forward(90)
    t.left(90)
    t.forward(90)
    t.end_fill()

    # 지붕
    t.penup()
    t.goto(x, y + 90)
    t.setheading(0)
    t.pendown()
    t.fillcolor(roof_color)
    t.begin_fill()
    t.forward(90)
    t.left(120)
    t.forward(90)
    t.left(120)
    t.forward(90)
    t.end_fill()

    # 창문
    t.penup()
    t.goto(x + 25, y + 35)
    t.setheading(0)
    t.pendown()
    t.fillcolor("white")
    t.begin_fill()
    t.forward(40)
    t.left(90)
    t.forward(28)
    t.left(90)
    t.forward(40)
    t.left(90)
    t.forward(28)
    t.end_fill()


def draw_car(x, y, color):
    # 차체
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.forward(90)
    t.left(90)
    t.forward(35)
    t.left(90)
    t.forward(90)
    t.left(90)
    t.forward(35)
    t.end_fill()

    # 차 지붕
    t.penup()
    t.goto(x + 20, y + 35)
    t.setheading(0)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.forward(50)
    t.left(90)
    t.forward(25)
    t.left(90)
    t.forward(50)
    t.left(90)
    t.forward(25)
    t.end_fill()

    # 왼쪽 바퀴
    t.penup()
    t.goto(x + 18, y - 15)
    t.setheading(0)
    t.pendown()
    t.fillcolor("gray")
    t.begin_fill()
    t.circle(15)
    t.end_fill()

    # 오른쪽 바퀴
    t.penup()
    t.goto(x + 72, y - 15)
    t.setheading(0)
    t.pendown()
    t.fillcolor("gray")
    t.begin_fill()
    t.circle(15)
    t.end_fill()


# --- 메인 실행 ---
draw_road()

draw_tree(-320, -120, "limegreen")
draw_house(-240, -120, "plum", "orange")
draw_house(-130, -120, "lightblue", "slateblue")
draw_house(-20, -120, "deepskyblue", "crimson")

draw_tree(100, -120, "yellowgreen")
draw_house(175, -120, "mediumpurple", "mediumpurple")
draw_tree(310, -120, "forestgreen")

draw_car(-210, -175, "darkslateblue")
draw_car(120, -175, "lavender")

t.hideturtle()
turtle.done()
