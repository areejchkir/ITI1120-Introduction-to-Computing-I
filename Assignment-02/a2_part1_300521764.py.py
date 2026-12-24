# Family name: Areej Chkir
# Student number:  300521764
# Course: IT1 1120 
# Assignment Number 2
# Year 2026


import math
import random


def elementary_school_quiz(flag, n):
    # Your code for elementary_school_quiz function goes here (instead of keyword pass)
    # Your code should include  dosctrings and the body of the function
    #
    # Preconditions: flag is 0 or 1, n is 1 or 2
    pass

    ''' (int, int)-> int
    Generates n math questions involving powers of 2 or logarithms
    and returns the number of questions answered correctly.
    Flag is 0 or 1, n is 1 or 2
    '''
    correct = 0

    for i in range(n):
        number = random.randint(0,10)

        print("Question " + str(i + 1) + ":")

        if flag == 0:
             answer = int(input("2 to what is " + str(2 ** number) + " i.e. what is the result of log_2 (" + str(2 ** number) + ")? "))

             if answer == number:
                correct += 1

        else:
            answer = int(input("What is the result of 2^" + str(number) + "? "))

            if answer == 2 ** number:
                correct += 1

    return correct



def high_school_quiz(a,b,c):
    '''(number, number, number) -> None
    Displays a quadratic equation and its solutions.
    a, b, and c are real numbers.
    '''

    # Case 1: a = 0

    if a == 0:

        if b == 0 and c == 0:
            print("The quadratic equation " + str(a) + "·x + " + str(c) + " = 0")
            print("is satisfied for all numbers x")

        elif b == 0:
            print("The quadratic equation " + str(a) + "·x + " + str(c) + " = 0")
            print("is satisfied for no number x")

        else:
            print("The linear equation " + str(b) + "·x + " + str(c) + " = 0")

            x = -c / b

            print("has the following root/solution: " + str(round(x, 4)))


    # Case 2: a != 0

    else:
        print("The quadratic equation " + str(a) + "·x^2 + " + str(b) + "·x + " + str(c) + " = 0")

        discriminant = b ** 2 - 4 * a * c

        if discriminant > 0:
            x1 = (-b + math.sqrt(discriminant)) / (2 * a)
            x2 = (-b - math.sqrt(discriminant)) / (2 * a)

            print("has the following real roots:")
            print(str(x1) + " and " + str(x2))

        elif discriminant == 0:
            x = -b / (2 * a)

            print("has only one solution, a real root:")
            print(str(x))

        else:
            real_part = -b / (2 * a)
            imaginary_part = math.sqrt(-discriminant) / abs(2 * a)

            print("has the following two complex roots:")
            print(str(real_part) + " + i " + str(imaginary_part))
            print("and")
            print(str(real_part) + " - i " + str(imaginary_part))

# main

# your code for the welcome tmessage goes here

print("*******************************************")
print("*                                         *")
print("* __Welcome to my math quiz-generator__ * *")
print("*                                         *")
print("*******************************************")
print()


name=input("What is your name? ")

status=input("Hi "+name+". Are you in? Enter \n1 for elementary school\n2 for high school or\n3 or other character(s) for none of the above?\n")

if status=='1':
    # your code goes here

    message = "__" + name + ", welcome to my quiz-generator for elementary school students.__"
    width = len(message) + 4

    print("*" * width)
    print("*" + " " * (width - 2) + "*")
    print("* " + message + " *")
    print("*" + " " * (width - 2) + "*")
    print("*" * width)
    print()

    practice = input(name + " what would you like to practice? Enter\n"
                     "0 for inverse of exponentiation\n"
                     "1 for exponentiation\n")

    if practice != "0" and practice != "1":
        print("Invalid chose. Only 0 or 1 is accepted.")

        
    else:
        n = int(input("How many practice questions would you like to do? Enter 0, 1, or 2: "))

        if n != 0 and n != 1 and n != 2:
            print("Only 0,1, or 2 are valid choices for the number of questions.")

        elif n == 0:
            print("Zero questions. OK. Good bye")

        else:
            print(name + ", here is your " + str(n) + " questions:")

            score = elementary_school_quiz(int(practice), n)

            if score == n:
                print("Congratulations " + name + "! You'll probably get an A tomorrow.")

            elif score == n / 2:
                print("You did ok " + name + ", but I know you can do better.")

            else:
                print("I think you need some more practice " + name + ".")


elif status=='2':

    # your code for welcome message
    message = "__quadratic equation, a·x^2 + b·x + c= 0, solver for " + name + "__"

    width = len(message) + 4

    print("*" * width)
    print("*" + " " * (width - 2) + "*")
    print("* " + message + " *")
    print("*" + " " * (width - 2) + "*")
    print("*" * width)
    print()
    
    flag = True

    while flag:
        question=input(name+", would you like a quadratic equation solved? ")

        # your code to handle varous form of "yes" goes here

        if question.strip().lower() != "yes":
            flag = False
        else:
            print("Good choice!")
            # your code goes here (i.e ask for coefficients a,b and c and call)
            # then make a function call and pass to the fucntion
            # the three coefficients the pupil entered
            
            a = float(input("Enter the coefficient a: "))
            b = float(input("Enter the coefficient b: "))
            c = float(input("Enter the coefficient c: "))

            high_school_quiz(a,b,c)
 
else:
    # your code goes here
    print("Sorry " + name + ", you are not  a target audience for this software.")
    pass

print("Good bye "+name+"!")

