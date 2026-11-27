# def fizz_buzz(n):
#     for i in range(1, n+1):
#         if i % 3 == 0 and i % 5 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 5 == 0:
#             print("Buzz")
#         else:
#             print(i)
# fizz_buzz(16)
#
# def digit_sum(n):
#     total = 0
#     while n > 0:
#         total = total + n % 10
#         n = n // 10
#     return total
# print(digit_sum(1234))
#
# def alternate_case(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         else:
#             result = result + s[i].lower()
#     return result
# print(alternate_case("Hello World"))
#
# import turtle
#
# def draw_polygon(t, sides, length):
#     angle = 360 / sides
#     for side in range(sides):
#         t.forward(length)
#         t.left(angle)
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.pensize(3)
# colors = ["red", "yellow", "blue"]
#
# for i in range(3):
#     t.penup()
#     t.goto(-150+i*120,-30)
#     t.pendown()
#     t.color(colors[i])
#     draw_polygon(t, i+3, length=60)
# wn.exitonclick()
#
# import turtle
# def filled_square(t, size, color):
#     t.color("black",color)
#     t.begin_fill()
#     t.forward(size)
#     t.left(90)
#     t.forward(size)
#     t.left(90)
#     t.forward(size)
#     t.left(90)
#     t.forward(size)
#     t.left(90)
#     t.end_fill()
# t = turtle.Turtle()
# t.pensize(2)
# wn = t.screen
# wn.bgcolor("lightgreen")
# colors = ["red", "blue"]
# for i in range(5):
#     color = colors[i % 2]
#     t.penup()
#     t.goto(-165+i*75,-25)
#     t.pendown()
#     filled_square(t, 50, color)
#
# wn.exitonclick()
#
# import turtle
# def draw_square(t, size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
# t = turtle.Turtle()
# wn = turtle.Screen()
# t.pensize(2)
# wn.bgcolor("lightgreen")
# for i in range(1,13):
#     draw_square(t, 80)
#     t.left(30)
# wn.exitonclick()
#
# import turtle
# def draw_square(t, size, filled):
#     if filled:
#         t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     if filled:
#         t.end_fill()
#
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.speed(0)
# size = 40
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(-120 + col * size, 120 + row * size)
#         t.pendown()
#         draw_square(t, size, (row + col)%2 == 0)
#
# wn.exitonclick()
