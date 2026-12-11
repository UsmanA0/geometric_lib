import math

from validation import check_lengths


def area(r):
    '''Accepts the radius of a circle and returns its area'''
    check_lengths(r)
    return math.pi * r * r


def perimeter(r):
    '''Accepts the radius of a circle and returns its perimeter'''
    check_lengths(r)
    return 2 * math.pi * r

