from validation import check_lengths


def area(a):
    '''Accepts the side of a square and returns its area'''
    check_lengths(a)
    return a * a


def perimeter(a):
    '''Accepts the side of a square and returns its perimeter'''
    check_lengths(a)
    return 4 * a
