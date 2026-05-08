import turtle
import random
#makking stuff
score=0
life=5


window = turtle.Screen()
window.bgcolor("black")
window.setup(width=400, height=600)
window.tracer(0)
window.title('cath game')

speedp=20

speed = 20

score1=turtle.Turtle()
score1.color("white")
score1.speed(0)
score1.penup()
score1.goto(100,190)

life1=turtle.Turtle()
life1.color("white")
life1.speed(0)
life1.penup()
life1.goto(-100,190)

player = turtle.Turtle()
player.color("white")
player.shape("square")
player.shapesize(stretch_wid=0.5, stretch_len=5)
player.penup()
player.goto(0,-180)

ball1=turtle.Turtle()
ball1.color("red")
ball1.speed(0)
ball1.shape("circle")
ball1.penup()
ball1.goto((random.randint(-200,200)),random.randint(-200,0))

bball=turtle.Turtle()
bball.color("yellow")
bball.speed(0)
bball.shape("circle")
bball.penup()

ball=turtle.Turtle()
ball.color("blue")
ball.speed(0)
ball.penup()
ball.goto(random.randint(-200,200),random.randint(-200,0))
ball.shape("circle")


ball2=turtle.Turtle()
ball2.color("purple")
ball2.speed(0)
ball2.penup()
ball2.goto(random.randint(-200,200),random.randint(-200,0))
ball2.shape("square")
ball2.shapesize(stretch_wid=1, stretch_len=0.5)

ball3=turtle.Turtle()
ball3.color("lime")
ball3.speed(0)
ball3.penup()
ball3.goto(random.randint(-200,200),random.randint(-200,0))
ball3.shape("circle")

ball4=turtle.Turtle()
ball4.color("grey")
ball4.speed(0)
ball4.penup()
ball4.goto(random.randint(-200,200),random.randint(-200,0))
ball4.shape("square")

allbalyspeed=0.1
#speed
ball2.yspeed = allbalyspeed
ball2.xspeed = allbalyspeed
ball3.yspeed = allbalyspeed
ball3.xspeed = allbalyspeed
ball4.yspeed = allbalyspeed
ball4.xspeed = allbalyspeed
ball.yspeed = allbalyspeed
ball.xspeed = allbalyspeed
ball1.xspeed = allbalyspeed
ball1.yspeed = allbalyspeed
bball.yspeed = 100
bball.xspeed = 100
#move
def move_ball():
    ball.sety(ball.ycor() - ball.yspeed)

def move_ball1():
    ball1.sety(ball1.ycor() - ball1.yspeed)

def move_ball2():
    ball2.sety(ball2.ycor() - ball2.yspeed)

def move_ball3():
    ball3.sety(ball3.ycor() - ball3.yspeed)
def move_ball4():
    ball4.sety(ball4.ycor() - ball4.yspeed)

def go_left():
    if player.xcor()>=-149:
        player.setx(player.xcor() - speedp)
def go_left1():
    if player.xcor()<=149:
        player.setx(player.xcor() - speedp)
def go_right():
    if player.xcor()<=149:
        player.setx(player.xcor() + speedp)
def go_right1():
    if player.xcor()>=-149:
        player.setx(player.xcor() + speedp)
def go_left2():
    if player.xcor()>=-149:
        player.setx(player.xcor() - speedp)
def go_left3():
    if player.xcor()<=149:
        player.setx(player.xcor() - speedp)
def go_right2():
    if player.xcor()<=149:
        player.setx(player.xcor() + speedp)
def go_right3():
    if player.xcor()>=-149:
        player.setx(player.xcor() + speedp)
def go_left6():
    if player.xcor()>=-149:
        player.setx(player.xcor() - speedp)
def go_left7():
    if player.xcor()<=149:
        player.setx(player.xcor() - speedp)
def go_right4():
    if player.xcor()<=149:
        player.setx(player.xcor() + speedp)
def go_right5():
    if player.xcor()>=-149:
        player.setx(player.xcor() + speedp)
def go_left4():
    if player.xcor()>=-149:
        player.setx(player.xcor() - speedp)
def go_left5():
    if player.xcor()<=149:
        player.setx(player.xcor() - speedp)
def go_right6():
    if player.xcor()<=149:
        player.setx(player.xcor() + speedp)
def go_right7():
    if player.xcor()>=-149:
        player.setx(player.xcor() + speedp)

window.listen()
window.onkey(go_left, "Left")
window.onkey(go_right, "Right")
window.onkey(go_left1, "Left")
window.onkey(go_right1, "Right")
window.onkey(go_left2, "Left")
window.onkey(go_right2, "Right")
window.onkey(go_left3, "Left")
window.onkey(go_right3, "Right")

if score <= 9:
    bball.goto(100000000000000000000, 10000000000000000000)
if score > 9:
    ball.goto(00000000000000000000, 0000000000000000)

    def move_ball():
        bball.sety(bball.ycor() + bball.yspeed)
        if bball.ycor() > 300 or bball.ycor() < -300:
            bball.yspeed *= -1
        bball.setx(bball.xcor() + bball.xspeed)
        if bball.xcor() > 180 or bball.xcor() < -180:
            bball.xspeed *= -1
while True:

    if score <= 9:
        bball.goto(100000000000000000000, 10000000000000000000)
    if score > 9:
        ball.goto(00000000000000000000, 0000000000000000)
    move_ball()



    if ball.ycor() < -300:
        ball.goto(random.randint(-200, 200),300)
    if player.distance(ball) < 45:
        ball.goto(random.randint(-200, 200),300)
        score += 1
        allbalyspeed *= 2
        speed+=10
        score1.clear()
        score1.write(f'score:{score} ', align="center", font=("Courier", 24, "normal"))
        speedp *= 1.5
        life1.clear()
        life1.write(f'life:{life} ', align="center", font=("Courier", 24, "normal"))


    if ball1.ycor() < -300:
        ball1.goto(random.randint(-200, 200),300)
    if player.distance(ball1) < 45:
        ball1.goto(random.randint(-200, 200),300)
        score += 1
        allbalyspeed *= 2
        speed += 10
        score1.clear()
        score1.write(f'score:{score} ', align="center", font=("Courier", 24, "normal"))
        speedp/=1.5
        life1.clear()
        life1.write(f'life:{life} ', align="center", font=("Courier", 24, "normal"))


    if ball2.ycor() < -300:
        ball2.goto(random.randint(-200, 200), 300)
    if player.distance(ball2) < 45:
        ball2.goto(random.randint(-200, 200), 300)
        score += 1
        allbalyspeed *= 2
        speed += 10
        score1.clear()
        score1.write(f'score:{score} ', align="center", font=("Courier", 24, "normal"))
        speedp*=-1
        life1.clear()
        life1.write(f'life:{life} ', align="center", font=("Courier", 24, "normal"))

    if ball3.ycor() < -300:
        ball3.goto(random.randint(-200, 200), 300)
    if player.distance(ball3) < 45:
        ball3.goto(random.randint(-200, 200), 300)
        life += 1
        allbalyspeed*=2
        speed += 10
        score += 1
        score1.clear()
        score1.write(f'score:{score} ', align="center", font=("Courier", 24, "normal"))
        life1.clear()
        life1.write(f'life:{life} ', align="center", font=("Courier", 24, "normal"))

    if ball4.ycor() < -300:
        ball4.goto(random.randint(-200, 200), 300)
        life -= 1
    if player.distance(ball4) < 45:
        ball4.goto(random.randint(-200, 200), 300)
        life -= 1
        score+=1
        score1.clear()
        score1.write(f'score:{score} ', align="center", font=("Courier", 24, "normal"))
        life1.clear()
        life1.write(f'life:{life} ', align="center", font=("Courier", 24, "normal"))


    if score == 20:
        print('you win')
        break
    move_ball()
    move_ball4()
    move_ball3()
    move_ball2()
    move_ball1()

    if life == 0:
        print('you lose')
        break

    if speedp == 0:
        speedp = 1
    if speedp > 100:
        speedp = 100
    window.update()