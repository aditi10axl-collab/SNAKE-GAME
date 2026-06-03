import turtle
import time
import random

delay = 0.1
score = 0
high_score = 4500  

wn = turtle.Screen()
wn.title("Pink Snake & Ice-Cream Game")
wn.bgcolor("#5c2e00")  
wn.setup(width=600, height=600)
wn.tracer(0)

#snake ki mundi
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("#ff66b2")  
head.penup()
head.goto(0, 0)
head.direction = "stop"

#khaaaaaaaaanaaaaaaaaaaaaa

food = turtle.Turtle()
food.speed(0)
food.shape("triangle")  
food.color("#ff99cc")   
food.setheading(270)    
food.penup()
food.goto(0, 100)


segments = []


pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("#ff99cc")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0   |   Level: 1", align="center", font=("Courier", 18, "bold"))

#goizz ab hum bottom mein jaayenge
pen_bottom = turtle.Turtle()
pen_bottom.speed(0)
pen_bottom.color("#ff99cc")
pen_bottom.penup()
pen_bottom.hideturtle()
pen_bottom.goto(120, -280)
pen_bottom.write(f"High Score: {high_score}", align="center", font=("Courier", 14, "bold"))

#goizz ab hume snake ko vash mein karna hai

def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# Keyboard bindings (Arrow Keys mapping)
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

# 6. Main Game Loop
while True:
    wn.update()

   
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "stop"
        
      
        for segment in segments:
            segment.goto(1000, 1000)
        segments.clear()
        
        score = 0
        delay = 0.1
        pen.clear()
        pen.write("Score: {}   |   Level: 1".format(score), align="center", font=("Courier", 18, "bold"))

    if head.distance(food) < 20:
       
        x = random.randint(-280, 280)
        y = random.randint(-280, 240)
        food.goto(x, y)

       
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("#ffb3d9")  
        new_segment.penup()
        segments.append(new_segment)

        # Increase score
        score += 50  # Image ke mutabik high scoring scale rakha hai
        if score > high_score:
            high_score = score
            pen_bottom.clear()
            pen_bottom.write(f"High Score: {high_score}", align="center", font=("Courier", 14, "bold"))
            
        level = 1 + (score // 500)  # Level increases every 500 points
        
        pen.clear()
        pen.write("Score: {}   |   Level: {}".format(score, level), align="center", font=("Courier", 18, "bold"))

    # Move the body segments in reverse order
    for index in range(len(segments)-1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)

    # Move segment 0 to where the head is
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

    # Check for body collision (Saanp apni hi punch se takra gaya)
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"
            for s in segments:
                s.goto(1000, 1000)
            segments.clear()
            score = 0
            delay = 0.1
            pen.clear()
            pen.write("Score: {}   |   Level: 1".format(score), align="center", font=("Courier", 18, "bold"))

    time.sleep(delay)

wn.mainloop()