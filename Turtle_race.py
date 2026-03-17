import turtle as t
import random as r

screen = t.Screen()
screen.setup(500,400)
User_bet = screen.textinput(title="Make a bet ",prompt="Which turtle will win the race : ")
colour = ["green","red","blue","pink","purple","orange"]
move_forward = [10,20,30]
y_position =[-70,-40,-10,20,50,88]
race_is_on = False
all_turtle = []
for Turtle_index in range(0,6):
    new_turtle = t.Turtle("turtle")
    new_turtle.penup()
    new_turtle.color(colour[Turtle_index])
    new_turtle.goto(-230,y_position[Turtle_index])
    all_turtle.append(new_turtle)


if User_bet:
    race_is_on = True
while race_is_on:
     for turtle in all_turtle:
         if turtle.xcor() > 230 :
             race_is_on = False
             winning_colour = turtle.pencolor()
             if User_bet == winning_colour:
                print(f" You won , the winning colour is {winning_colour}")
             else:
                print(f"You lost , the winning colour is {winning_colour}")

         random_distance = r.randint(0,10)
         turtle.forward(random_distance)

screen.exitonclick()
