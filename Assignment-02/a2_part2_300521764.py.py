# Family name: Areej Chkir
# Student number:  300521764
# Course: IT1 1120 
# Assignment Number 2
# Year 2026


import math

# Part 2 : A Library of Functions

########################
# Question 2.1
########################

def min_enclosing_rectangle(radius, x, y):
    ''' (number, number, number) -> tuple or None
    Return the bottom-left corner of the smallest rectangle enclosing
    the circle. Return None when radius is negative.
    '''
    if radius < 0:
        return None
    return(x - radius, y - radius)


########################
# Question 2.2
########################

def vote_percentage(results):
    ''' (str) -> float
    Return the proportion of yes votes among all yes and no votes.
    Assume results contains at least one yes or no.
    '''
    yes_count = results.count('yes')
    no_count = results.count('no')
    return yes_count / (yes_count + no_count)


########################
# Question 2.3
########################

def vote():
    '''() -> None
    Ask for the votes and print the outcome of the proposal.
    '''
    results = input('Enter the yes, no, abstained votes one by one and then press enter:\n')
    percentage = vote_percentage(results)

    if percentage == 1:
        print('proposal passes unanimously')
    elif percentage >= 2/3:
        print('proposal passes with super majority')
    elif percentage >= 1/2:
        print('proposal passes with simple majority')
    else:
        print('proposal fails')


########################
# Question 2.4
########################

def l2lo(w):
    ''' (number) -> (int, number)
    Return l and o such that w = l + o/16, where l is an integer
    and o is non-negative and smaller than 16.
    Assume w is non-negative.
    '''
    l = math.floor(w)
    o = (w-l) * 16
    return (l, o)