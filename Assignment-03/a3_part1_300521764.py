# Family name: Areej Chkir
# Student number:  300521764
# Course: IT1 1120 
# Assignment Number 3
# Year 2026


def is_up_monotone(X, d):
    '''(str, str) -> bool
    Print the sequence formed by splitting X into chunks of size int(d),
    and return whether the sequence is strictly increasing.
    '''
    chunk_size = int(d)
    chunks = []
    for start in range(0, len(X), chunk_size):
        chunks.append(X[start:start + chunk_size])

    print(', '.join(chunks))

    for index in range(1, len(chunks)):
        if int(chunks[index]) <= int(chunks[index - 1]):
            return False
    return True


# you can add more function definitions here if you like

def print_starred_message(message):
    '''(str) -> None
    Print message surrounded by a border of stars.
    '''
    width = len(message) + 4
    border = "*" * width
    empty_line = "*" + " " * (width - 2) + "*"

    print(border)
    print(empty_line)
    print("* " + message + " *")
    print(empty_line)
    print(border)


# main

print_starred_message("__Welcome to up-monotone inquiry.__")
name = input("\nWhat is your name? ").strip()
print()
print_starred_message("__" + name + ", welcome to up-monotone inquiry.__")
flag = True

while flag:
    question = input(name + ", would you like to test if a number admits " "an up-monotone split of given size? ")
    question = question.strip().lower()

    if question == "no":
        flag = False
    elif question == "yes":
        print("Good choice!")

        X = input("Enter a positive integer: ").strip()

        if not X.isdigit():
            print("The input can only contain digits. Try again.")
        elif int(X) == 0:
            print("The input has to be a positive integer. Try again.")
        else:
            print("Input the split. The split has to divide " "the length of " + X + " i.e. " + str(len(X)))

            d = input().strip()
            if not d.isdigit():
                print("The split can only contain digits. Try again.")
            elif int(d) == 0:
                print("The split has to be positive. Try again.")
            elif len(X) % int(d) != 0:
                print(d + " does not divide " + str(len(X)) + ". Try again.")

            else:
                result = is_up_monotone(X, d)
                if result:
                    print("The sequence is up-monotone")
                else:
                    print("The sequence is not up-monotone")

    else:
        print("Please enter yes or no. Try again.")

print_starred_message("__Good bye " + name + "!__")