import turtle
import random

# Konfigurasi layar
screen = turtle.Screen()
screen.bgcolor("white")
t = turtle.Turtle()
t.speed(0) # Kecepatan maksimal

def draw_stem(x, y, angle, length):
    t.penup()
    t.goto(x, y)
    t.setheading(angle)
    t.pendown()
    t.color("darkgreen")
    t.pensize(2)
    t.forward(length)

def draw_petal(radius, color):
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius, 60)
    t.left(120)
    t.circle(radius, 60)
    t.end_fill()

def draw_flower(x, y, petals, color, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    for _ in range(petals):
        draw_petal(size, color)
        t.left(360 / petals)

def draw_lavender(x, y):
    t.penup()
    t.goto(x, y)
    t.setheading(90)
    t.color("purple")
    for _ in range(8):
        t.pendown()
        t.begin_fill()
        t.circle(5)
        t.end_fill()
        t.penup()
        t.forward(12)

# 1. Menggambar Batang (Berkumpul di bawah)
stems = [
    (0, -200, 80, 250), (0, -200, 90, 280), (0, -200, 100, 250),
    (0, -200, 70, 200), (0, -200, 110, 200)
]
for s in stems:
    draw_stem(s[0], s[1], s[2], s[3])

# 2. Menggambar Bunga Merah (Tengah)
draw_flower(0, 50, 6, "crimson", 40)

# 3. Menggambar Bunga Pink
draw_flower(60, 80, 5, "hotpink", 35)

# 4. Menggambar Bunga Kuning Kecil
yellow_positions = [(-40, 20), (-60, 50), (40, 30), (20, 70)]
for pos in yellow_positions:
    draw_flower(pos[0], pos[1], 5, "gold", 15)

# 5. Menggambar Lavender (Ungu)
draw_lavender(-50, 80)

# 6. Menggambar Pita / Tali pengikat
t.penup()
t.goto(-20, -80)
t.pendown()
t.color("saddlebrown")
t.pensize(3)
t.setheading(-20)
t.circle(10, 360) # Simpul kiri
t.penup()
t.goto(20, -80)
t.pendown()
t.circle(10, 360) # Simpul kanan

# Sembunyikan turtle dan tampilkan hasil
t.hideturtle()
screen.mainloop()
