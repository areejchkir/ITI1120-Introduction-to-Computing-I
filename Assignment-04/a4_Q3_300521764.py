# Part 1 Question 3

def longest_run(numbers):
    '''(list) -> int
    Return the length of the longest sequence of consecutive equal values.
    '''
    if len(numbers) == 0:
        return 0

    longest = 1
    current = 1
    for index in range(1, len(numbers)):
        if numbers[index] == numbers[index - 1]:
            current += 1
        else:
            current = 1
        if current > longest:
            longest = current
    return longest


raw_input = input("Please input a list of numbers separated by space: ").strip().split()

numbers = []
for value in raw_input:
    numbers.append(float(value))

print(longest_run(numbers))
