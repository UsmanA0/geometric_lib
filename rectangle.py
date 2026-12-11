from validation import check_lengths


def area(a, b):
    '''Return the area of a rectangle with sides a and b.'''
    check_lengths(a, b)
    return a * b


def perimeter(a, b):
    '''Return the perimeter of a rectangle with sides a and b.'''
    check_lengths(a, b)
    return (2 * a) + (2 * b)

