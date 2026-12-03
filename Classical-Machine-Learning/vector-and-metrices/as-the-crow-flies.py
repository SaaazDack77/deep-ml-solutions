
from math import sqrt

def distance(a, b):
    # zip() pairs corresponding coordinates from both points.
    # For example: [0, 0] and [3, 4] -> (0, 3), (0, 4)

    # Calculate the squared difference between each coordinate pair.
    # Then sum all squared differences and take the square root.
    return sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))

