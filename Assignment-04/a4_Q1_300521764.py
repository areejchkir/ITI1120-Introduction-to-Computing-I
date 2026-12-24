# Part 1 Question 1

def number_divisible(numbers, n):
    '''(list, int) -> int
    Return the number of elements in numbers that are divisible by n.
    n != 0
    '''
    count = 0
    for number in numbers:
        if number % n == 0:
            count += 1
    return count

raw_input = input("Please input a list of integers separated by spaces: ").strip().split()

numbers = []
for value in raw_input:
    numbers.append(int(value))

n = int(input("Please input an integer: "))
result = number_divisible(numbers, n)

print("The number of elements divisible by", n, "is", result)