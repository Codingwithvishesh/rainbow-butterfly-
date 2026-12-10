import turtle
import math
import colorsys
import recorder

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.colormode(1.0)
screen.tracer(0)

# Turtle setup
t = turtle.Turtle()
t.hideturtle()
t.pensize(3)
recorder.start("rainbow_butterfly_curve", every=1, zoom=2.8, center=(0, 40))

N, S = 1400, 60

# Draw butterfly curve
t.penup()
for i in range(N):
    a = i / N * 12 * math.pi

    r = (
        math.exp(math.cos(a))
        - 2 * math.cos(4 * a)
        - math.sin(a / 12) ** 5
    )

    x = S * r * math.sin(a)
    y = S * r * math.cos(a)

    # Rainbow color
    t.color(colorsys.hsv_to_rgb((i / N + 0.1) % 1, 1, 1))

    t.goto(x, y)
    if i == 0:
        t.pendown()

    if i % 7 == 0:
        t.goto(0, 0)
        t.goto(x, y)
        t.dot(7)

    if i % 3 == 0:
        screen.update()

screen.update()
recorder.stop()
turtle.done()
