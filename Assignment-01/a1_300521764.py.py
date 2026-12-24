# Family name: Areej Chkir
# Student number:  300521764
# Course: IT1 1120 
# Assignment Number 1
# Year 2026

import turtle
import math

########################
# Question 1
########################

def mh2kh(s):
     '''(number) -> number
     Returns the speed s converted from miles/hour to kilometres/hour.
     '''
     return s * 1.609344

#######################
# Question 2
#######################

def pythagorean_pair(a, b):
     '''(int, int) -> bool
     Return True if a and b are a Pythagorean pair, and False otherwise.
     a and b are integers
     '''
     c = math.sqrt(a**2 + b**20)
     return c == int(c)
     

#######################
# Question 3
#######################
     
def in_out(xs,ys,side):
    '''(number, number, number) -> None
    Prints True if the query point is inside the square
    whose bottom left corner is (xs, ys), and False otherwise.
    '''
    x = float(input("Enter a number for the x coordinate of a query point: "))
    y = float(input("Enter a number for the y coordinate of a query point: "))

    print(xs <= x <= xs + side and ys <= y<= ys + side)
          
#######################
# Question 4
#######################

def safe(n):
    '''(int) -> bool
    Returns True if n is a safe number, and False otherwise.
    n is a non-negative integer that has 2 digits at most.
    '''
    return(n%9 != 0 and n%10 != 9 and n//10 != 9)

#######################
# Question 5
#######################

def quote_maker(quote, name, year):
    ''' (str, str, int) -> str
    Return a sentence containing a quote, a name, and a year.
    '''
    return('In '+ str(year) + ', a person called ' + name+ 'said: "' + quote + '"')

#######################
# Question 6
#######################

def quote_displayer():
    '''() -> None
    Prompts the user for a quote, name, and year.
    Prints the resulting sentence
    '''
    quote = input("Give me a quote: ")
    name = input("Who said that? ")
    year = int(input("What year did she/he say that? "))

    print(quote_maker(quote, name, year))

#######################
# Question 7
#######################

def rps_winner():
    '''() -> None
    Prompts two players for their choice between rock, paper, and scissors.
    Displays whether player 1 wins, and whether the game is a tie.
    '''
    p1 = input("What choice did player 1 make? "
               "\nType one of the follwing options: rock, paper, scissors: ")
    p2 = input("What choice did player 2 make? "
               "\nType one of the follwing options: rock, paper, scissors: ")

    p1_wins = ((p1 == "rock" and p2 == "scissors") or
               (p1 == "paper" and p2 == "rock") or
               (p1 == "scissors" and p2 == "paper"))

    tie = p1 == p2

    print("Player 1 wins. That is", p1_wins)
    print("It is a tie. That is not", not tie)

#######################
# Question 8
#######################

def fun(x):
    '''(number) -> number
    Solves 10^(4y) = x+3 for y and returns y.
    x is a positive number.
    '''
    return math.log10(x+3) / 4

#######################
# Question 9
#######################

def ascii_name_plaque(name):
    '''(str) -> None
    Prints a name plaque containing that person's name.
    '''
    stars = "*" * (len(name) + 8)

    print(stars)
    print("*" + " " * (len(name) + 6) + "*")
    print("* __" + name + "__ *")
    print("*" + " " * (len(name) + 6) + "*")
    print(stars)
    
#######################
# Question 10
#######################

def draw_house():
    '''() -> None
    Draws a house with Turtle graphics.
    At least two distinct regions must be filled with color
    '''

    # Ground
    turtle.penup()
    turtle.goto(-340, -205)
    turtle.pendown()

    turtle.pensize(10)
    turtle.goto(340, -205)

    # Base of house
    turtle.penup()
    turtle.goto(-250, -200)
    turtle.pendown()
    turtle.pensize(2)
    
    turtle.forward(500)
    turtle.left(90)
    turtle.forward(200)
    turtle.left(90)
    turtle.forward(160)
    turtle.left(90)
    turtle.forward(200)
    turtle.right(90)
    turtle.forward(400)
    turtle.right(90)
    turtle.forward(200)
    turtle.left(90)

    turtle.forward(50)
    turtle.right(135)
    turtle.forward(320)
    turtle.right(95)
    turtle.forward(295)
    turtle.left(50)
    turtle.forward(40)

    # Roof
    turtle.forward(220)
    turtle.left(120)
    turtle.forward(260)
    turtle.left(60)
    turtle.forward(322)

    # Chimney
    turtle.penup()
    turtle.goto(135, 226)
    turtle.pendown()

    turtle.right(90)
    turtle.forward(50)
    turtle.left(95)
    turtle.forward(35)
    turtle.left(85)
    turtle.forward(47)

    # Door
    turtle.penup()
    turtle.goto(-80, -200)
    turtle.pendown()

    turtle.right(180)
    turtle.forward(200)
    turtle.left(90)
    turtle.forward(120)
    turtle.left(90)
    turtle.forward(200)

    # Door handle
    turtle.penup()
    turtle.goto(-200, -100)
    turtle.pendown()

    turtle.left(90)
    turtle.forward(24)
    turtle.right(90)
    turtle.forward(16)

    # Square window
    turtle.penup()
    turtle.goto(135, -70)
    turtle.pendown()

    turtle.fillcolor("yellow")
    turtle.begin_fill()
    turtle.pensize(5) 
    turtle.forward(70)
    turtle.left(90)
    turtle.forward(70)
    turtle.left(90)
    turtle.forward(70)
    turtle.left(90)
    turtle.forward(70)
    turtle.end_fill()

    turtle.penup()
    turtle.goto(205, -105)
    turtle.pendown()
    turtle.forward(70)

    turtle.penup()
    turtle.goto(170, -70)
    turtle.pendown()
    turtle.left(90)
    turtle.forward(70)

    # Circle window
    turtle.penup()
    turtle.goto(90, 115)
    turtle.pendown()
    turtle.pensize(6)
    turtle.fillcolor("yellow")
    turtle.begin_fill()
    turtle.circle(40)
    turtle.end_fill()


draw_house()
turtle.done()
    
#######################
# Question 11
#######################

def alogical(n):
    '''(number) -> int
    Returns the minimum number of times n must be divided by
    2 in order to obtain a bunber less than or equal to 1.
    n is greater or equal to 1.
    '''
    return math.ceil(math.log(n, 2))

#######################
# Question 12
#######################

def cad_cashier(price, payment):
    '''(number, number) -> number
    Returns the change owed in Canadian dollars, rounded up to the nearest 5 cents.
    payment is greater than or equal to price.
    '''
    change = payment - price
    return round(change*20) / 20
    
#######################
# Question 13
#######################

def min_CAD_coins(price, payment):
    '''(number, number) -> tuple
    Returns the minimum number of toonies, loonies, quarters, dimes
    and nickels needed to give the right amount of change.
    '''

    change = cad_cashier(price, payment)
    cents = int(round(change * 100))

    t = cents // 200
    cents = cents % 200

    l = cents // 100
    cents = cents % 100

    q = cents // 25
    cents = cents % 25

    d = cents // 10
    cents = cents % 10

    n = cents // 5

    return(t, l, q, d, n)
