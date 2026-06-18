from turtle import Turtle, Screen
import random
window = Screen()

window.title("Welcome to the Turtle Demo!")
window.setup(width=800, height=400)
window.bgcolor("white") 

colors = ["red", "green", "blue"]
y_positions = [-70, 0, 70]

turtles = []
user_bet = window.textinput("Make your bet", "Which turtle will win the race? (red, green, blue)")

for i in range(3):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[i])
    new_turtle.penup()
    new_turtle.goto(x=-380, y=y_positions[i])
    turtles.append(new_turtle)

def race_turtles():
    is_race_on = True
    while is_race_on:
        for turtle in turtles:
            
            if turtle.xcor() > 380:
                is_race_on = False
                winning_color = turtle.pencolor()
                display_result(winning_color)
                
            else:
                turtle.forward(random.randint(1,5))
            

def display_result(winning_color):
    result_turtle = Turtle()
    result_turtle.hideturtle()
    result_turtle.goto(0,0)
    result_turtle.pendown()

    if winning_color == user_bet:
        window.bgcolor("green")
        result_turtle.color("black")
        result_turtle.write("You win!" , align = "center" ,font=("Arial",28, "normal"))

    else:
        window.bgcolor("red")
        result_turtle.color("black")
        result_turtle.write ("You lose!" , align = "center", font=("Arial",28, "normal"))

race_turtles()

window.exitonclick()