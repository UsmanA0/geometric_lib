from validation import check_lengths


def area(a, h):
    '''Return the area from the base and its corresponding height.'''
    check_lengths(a, h)
    return a * h / 2


def perimeter(a, b, c):
    '''Accepts the 3 side of a triangle and returns its perimeter'''
    check_lengths(a, b, c)
    if a + b < c or a + c < b or b + c < a:
        raise ValueError("Одна сторона больше суммы двух других")
    return a + b + c
