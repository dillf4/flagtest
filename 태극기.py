#태극기 만들기
import turtle as t
t.speed(3)

#시작점
t.shape("turtle")
t.penup()
t.backward(100)
t.pendown()
t.left(90)

#파란 원
t.color('blue')
t.begin_fill()
t.circle(-100)
t.end_fill()

#빨간 원
t.color('red')
t.begin_fill()
t.circle(-100, 180)
t.circle(-50, -180)
t.circle(50, -180)
t.end_fill()

#괘
t.penup()
t.left(90)
t.backward(200)
t.left(90)
t.forward(200)
t.right(45)
t.pendown()
t.color('black')
t.begin_fill()
t.forward(100)
t.left(90)
t.forward(50)
t.left(90)
t.forward(200)
t.left(90)
t.forward(50)
t.left(90)
t.forward(100)
t.end_fill()
