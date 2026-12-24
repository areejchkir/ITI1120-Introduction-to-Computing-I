# Family name: Areej Chkir
# Student number:  300521764
# Course: IT1 1120 
# Assignment Number 3
# Year 2026


# 2.1 summ_odd_divisors(n)

def sum_odd_divisors(n):
    '''(int) -> int or None
    Return None if n is 0; otherwise return the sum of its positive odd divisors.
    '''
    if n == 0:
        return None

    total = 0
    for divisor in range(1, abs(n) + 1):
        if divisor % 2 == 1 and n % divisor == 0:
            total += divisor

    return total


# 2.2 series_sum()

def series_sum():
    '''() -> float or None
    Prompt for a non-negative integer and return the sum of the series.
    '''
    n = int(input("Please enter a non-negative integer: "))
    if n < 0:
        return None

    total = 1000
    for denominator in range(1, n + 1): 
        total += 1 / (denominator ** 2)

    return total


# 2.3 pell(n)

def pell(n):
    '''(int) -> int or None
    Return the nth Pell number, or None if n is negative.
    '''
    if n < 0:
        return None
    if n == 0:
        return 0

    previous = 0
    current = 1
    for index in range(2, n + 1):
        next_pell = 2 * current + previous
        previous = current
        current = next_pell

    return current


# 2.4 countMembers(s)

def countMembers(s):
    '''(str) -> int
    Return the number of extraordinary characters in s.
    '''
    total = 0
    for character in s:
        if ('e' <= character <= 'j'
                or 'F' <= character <= 'X'
                or '2' <= character <= '6'
                or character == '!'
                or character == ','
                or character == '\\'):
            total += 1

    return total


# 2.5 casual_number(s)

def casual_number(s):
    '''(str) -> int or None
    Return the integer represented by s, or None if s is not a whole number.
    '''
    if len(s) == 0:
        return None

    negative = s[0] == '-'
    start = 0
    if s[0] == '-' or s[0] == '+':
        start = 1
    if start == len(s):
        return None

    value = 0
    group_length = 0
    commas_seen = False
    for index in range(start, len(s)):
        character = s[index]
        if '0' <= character <= '9':
            value = value * 10 + int(character)
            group_length += 1
        elif character == ',':
            if group_length == 0:
                return None
            if commas_seen and group_length != 3:
                return None
            if not commas_seen and group_length > 3:
                return None
            commas_seen = True
            group_length = 0
        else:
            return None

    if group_length == 0 or (commas_seen and group_length != 3):
        return None
    if negative:
        return -value
    return value


# 2.6 alienNumbers(s)

def alienNumbers(s):
    '''(str) -> int
    Return the value represented by the alien numeral s.
    '''
    return sum(s.count(symbol) * value for symbol, value in {'T': 1024, 'y': 598, '!': 121, 'a': 42, 'N': 6, 'U': 1}.items())


# 2.7 alienNumbersAgain(s)

def alienNumbersAgain(s):
    '''(str) -> int
    Return the value represented by the alien numeral s without string methods.
    '''
    total = 0
    for character in s:
        if character == 'T':
            total += 1024
        elif character == 'y':
            total += 598
        elif character == '!':
            total += 121
        elif character == 'a':
            total += 42
        elif character == 'N':
            total += 6
        elif character == 'U':
            total += 1

    return total


# 2.8 encrypt(s)

def encrypt(s):
    '''(str) -> str
    Return the encrypted version of s.
    '''
    reversed_s = s[::-1]
    encrypted = ''
    for index in range((len(s) + 1) // 2):
        encrypted += reversed_s[index]
        if index != len(s) - index - 1:
            encrypted += reversed_s[len(s) - index - 1]

    return encrypted


# 2.9 squarefree(S)

def weaveop(s):
    '''(str) -> str
    Return s with case-matched o and p inserted between adjacent letters.
    '''
    result = ''
    for index in range(len(s)):
        result += s[index]
        if (index < len(s) - 1 and s[index].isalpha()
                and s[index + 1].isalpha()):
            result += 'O' if s[index].isupper() else 'o'
            result += 'P' if s[index + 1].isupper() else 'p'

    return result


# 2.10 squarefree(s)

def squarefree(s):
    '''(str) -> bool
    Return whether s contains no repeated adjacent subwords.
    '''
    for start in range(len(s)):
        for length in range(1, (len(s) - start) // 2 + 1):
            if s[start:start + length] == s[start + length:start + 2 * length]:
                return False

    return True
