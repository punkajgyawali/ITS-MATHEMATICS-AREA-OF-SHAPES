# shapes.py
# Contains formulas and functions used by the ITS

def explain_triangle():
    return (
        "AREA OF TRIANGLE\n"
        "Formula: (1/2) × base × height\n"
        "Explanation: Multiply base and height, then divide by 2."
    )

def area_triangle(base, height):
    return 0.5 * base * height


def explain_square():
    return (
        "AREA OF SQUARE\n"
        "Formula: side × side\n"
        "Explanation: All sides are equal, so multiply the side length by itself."
    )

def area_square(side):
    return side * side


def explain_rectangle():
    return (
        "AREA OF RECTANGLE\n"
        "Formula: length × width\n"
        "Explanation: Multiply the two different sides (length and width)."
    )

def area_rectangle(length, width):
    return length * width
