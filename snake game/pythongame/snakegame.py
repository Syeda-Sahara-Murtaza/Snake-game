import turtle                                      #turtle module is used to create simple graphics and game in python
import time                                        #It allows your program to use time-related functions
import winsound                                    #It lets your Python program play sounds on Windows
import random                                      #It allows your program to pick random numbers    #place the food at a random position

delay =0.1                                        #delay = 0.1 = snake speed is medium — not too fast, not too slow.
#score
score=0                                           #
high_score=0
#set up screen
wn=turtle.Screen()
wn.title('Snake game')
wn.bgcolor('pink')                             #background color
wn.setup(width=600,height=600)                 #set the screen size
wn.tracer(0)                                   #turns off the screen updates

#snake head
head=turtle.Turtle()
head.speed(0)                      #0 means fast speed
head.shape('circle')
head.color('white')
head.penup()                       #move but dont draw any lines
head.goto(0,0)                     #it will make snake head in the middle
head.direction='stop'               #the snake should not move yet 
    
# Snake eyes
left_eye = turtle.Turtle()
left_eye.speed(0)
left_eye.shape("circle")
left_eye.color("black")
left_eye.shapesize(0.2)               #It makes the turtle shape smaller.
left_eye.penup()

right_eye = turtle.Turtle()
right_eye.speed(0)
right_eye.shape("circle")
right_eye.color("black")
right_eye.shapesize(0.2)
right_eye.penup()

#snakefood
food=turtle.Turtle()
food.speed(0)
food.shape('circle')
food.color('red')
food.penup()
food.goto(0,0)
segments=[]                           #segments = [] = “start with no snake body pieces.”                    As the snake eats food, new segments are added to this list
#pen                                          #In the context of your snake game, pen is usually a turtle object used for writing text on the screen, like the score
pen=turtle.Turtle()
pen.speed(0)
pen.shape('circle')
pen.color('black')
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write('Score:0  High_Score:0',align='center',font=('Comic Sans MS', 24, 'bold'))         #In the snake game, this is used to show the current score and high score at the top of the screen.


#function                                                       #Changes the snake’s direction when you press arrow keys                  

def go_up():
    if head.direction !='down':
        head.direction='up'
def go_down():
    if head.direction !='up':
        head.direction='down'
def go_left():
    if head.direction !='right':
        head.direction='left'
def go_right():
    if head.direction !='left':
        head.direction='right'



def move():                                                  #Updates the snake’s position every frame
    if head.direction=='up':                                 #if head.direction == 'up':Checks if the snake’s current direction is up.If yes, the code inside 
        y=head.ycor()                                        #Gets the snake head’s current y-coordinate (vertical position).
        head.sety(y+20)                                       #Moves the snake up by 20 pixels.y + 20 means go higher on the screen.
    if head.direction=='down':
        y=head.ycor()
        head.sety(y-20)

    if head.direction=='left':
        x=head.xcor()
        head.setx(x-20)

    if head.direction=='right':
        x=head.xcor()
        head.setx(x+20)
def move_eyes():                                         #“Here is a small task called move_eyes.”
    offset_x = 5                                           #“These numbers decide how far the eyes sit from the head.
    offset_y = 7
    left_eye.goto(head.xcor() - offset_x, head.ycor() + offset_y)         #“Move the left eye a little left and up from the head.”
    right_eye.goto(head.xcor() + offset_x, head.ycor() + offset_y)        #“Move the right eye a little right and up from the head.
#keyboard bindings
wn.listen()                                          
wn.onkeypress(go_up,'w')                                 
wn.onkeypress(go_down,'s')
wn.onkeypress(go_left,'a')                                  
wn.onkeypress(go_right,'d')                              
#main game loop
while True:
    wn.update()                                         #is used in Python Turtle to manually refresh the screen

    #check for collision with border                       
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        winsound.PlaySound("hit.wav", winsound.SND_ASYNC)
        time.sleep(1)                                  #is used to pause the program for 1 second.
        head.goto(0,0)
        head.direction='stop'

        #hide the segments
        for segment in segments:
            segment.goto(1000,1000)                      #is a common trick in Snake games to “remove” a snake segment from the screen.
        #clear the segments list
        segments.clear()                                #is used to empty the list of snake body segments
        #reset score and delay (this was missing previously)
        score = 0
        delay = 0.1
        pen.clear()
        pen.write("Score: {}  High_Score: {}".format(score, high_score), align='center',font=('Comic Sans MS', 24, 'bold'))

    #check for collision with food
    if head.distance(food)<20:
        winsound.PlaySound("eat.wav", winsound.SND_ASYNC)
        #move food to random spot
        x=random.randint(-14,14)*20
        y=random.randint(-14,14)*20
        food.goto(x,y)

    #add a segment
        new_segment=turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape('circle')
        new_segment.color('grey')
        new_segment.penup()
        segments.append(new_segment)

    #shorten the delay
        delay-=0.001                        
    #increase score
        score+=10        
        if score>high_score:
            high_score=score
        pen.clear()
        pen.write("Score: {} high_score: {}".format(score,high_score),align='center',font=('Comic Sans MS', 24, 'bold'))


    #move the end segments first in reverse order
    for index in range(len(segments)-1,0,-1):
        x=segments[index-1].xcor()
        y=segments[index-1].ycor()
        segments[index].goto(x,y)
    #move segment 0 to where the head is
    if len(segments)>0:
         segments[0].goto(head.xcor(), head.ycor())

     # Move the head
    move()
    # Move the eyes with the head
    move_eyes()
    #check for head collision with body segments
    for segment in segments:
        if segment.distance(head)<20:
            winsound.PlaySound("hit.wav", winsound.SND_ASYNC)  
            time.sleep(1)
            head.goto(0,0)
            head.direction='stop'
            #hide the segments
            for segment in segments:
                segment.goto(1000,1000)
            #clear the segments list
            segments.clear()
        #reset the score
            score=0
            delay=0.1
            pen.clear()
            pen.write("Score: {} high_score: {}".format(score,high_score),align='center',font=('Comic Sans MS', 24, 'bold'))

    time.sleep(delay)                        #is used to pause the program for a short amount of time in the Snake game.


wn.mainloop()                                    #is used in Python Turtle to start the event loop.
