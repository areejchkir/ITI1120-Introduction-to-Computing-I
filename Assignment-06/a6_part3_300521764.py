def digit_sum(n):
    '''(int)->int
    Returns the sum of the digits of n using recursion.
    Precondition: n >= 0
    '''
    if n < 10:
        return n
    else:
        return n % 10 + digit_sum(n // 10)


def digital_root(n):
    '''(int)->int
    Returns the digital root of n using recursion.
    Precondition: n >= 0
    '''
    if n < 10:
        return n
    else:
        return digital_root(digit_sum(n))
    