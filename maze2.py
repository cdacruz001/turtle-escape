import turtle
import random
import time 

turtle.setup(400, 500)
wn = turtle.Screen()
wn.title("Handling keypresses!")
wn.bgcolor("skyblue")
tess = turtle.Turtle()
maze_maker = turtle.Turtle()
wall_length = 50
width = 5
maze_maker.pensize(5)
increase_amount = 15
wall_gap = 25
min_door_size = 20
max_door_size = 80
SCORE = 0
START_TIME = time.time() 
START_POS = (0, -75)

# Setup Tess
tess.shape("turtle")
tess.penup()
tess.setpos(START_POS)
tess.pendown()
tess.clear()
tess.speed(2)


score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.penup()
score_pen.goto(0, 220) 
score_pen.color("black")


maze_maker.hideturtle()
maze_maker.speed(0)

for i in range(20):
   wall_spread = random.randint(min_door_size, max_door_size)

for i in range(20):
   wall_section = random.randint(15, wall_length-20)
   maze_maker.forward(wall_section)
   maze_maker.penup()
   maze_maker.forward(wall_spread)
   maze_maker.pendown()
   maze_maker.forward(wall_length-(wall_section-wall_spread))
   maze_maker.right(90)
   wall_length+=15


def return_to_start():
    """Returns Tess to the beginning, subtracts 10 points, and jump scares."""
    global SCORE
    SCORE -= 10
    print(f"Wall touched! Score: {SCORE}")
    tess.penup()
    tess.setpos(START_POS)
    tess.pendown()
   
    wn.bgcolor("red")
    wn.update()
    time.sleep(0.05)
    wn.bgcolor("skyblue")


def check_collision_boundary():
    """A simplified collision check based on general bounds."""
    
    if abs(tess.xcor()) > 190 or abs(tess.ycor()) > 240:
        return True
    return False


def h1():
   tess.forward(10) 
   if check_collision_boundary():
       return_to_start()

def h2():
   tess.left(45)

def h3():
   tess.right(45)

def h4():
    wn.bye()

def update_score_timer():
    """Updates the scoreboard display (Step 5)."""
    global START_TIME, SCORE
    elapsed_time = int(time.time() - START_TIME)
    score_pen.clear()
    score_pen.write(f"Time: {elapsed_time}s | Score: {SCORE}", align="center", font=("Arial", 16, "normal"))
    wn.update()
    turtle.ontimer(update_score_timer, 100) # Keep updating

wn.onkey(h1, "Up")
wn.onkey(h2, "Left")
wn.onkey(h3, "Right")
wn.onkey(h4, "q")


update_score_timer()


wn.listen()
wn.mainloop()
