# Part 1 Question 2

def two_length_run(numbers):
    '''(list) -> bool
    Return True if numbers contains at least two consecutive equal values.
    '''
    for index in range(len(numbers) - 1):
        if numbers[index] == numbers[index + 1]:
            return True
    return False


raw_input = input("Please input a list of numbers separated by spaces: ").strip().split()

numbers = []
for value in raw_input:
    numbers.append(float(value))

print(two_length_run(numbers))
