# Eric and Noah, two avid dart players and close friends, were always on the lookout for new challenges to test their skills. One rainy afternoon, while they were brainstorming over a cup of coffee, Eric proposed a unique challenge - the Darts Challenge.
# In this challenge, they would use their knowledge of geometry and probability along with their dart-throwing prowess to solve a complex problem involving intersecting rectangles and dart throws within a confined space.
# The challenge was set: within a 10x10 dartboard, they needed to identify the intersection area of two randomly positioned rectangles. Moreover, they had to determine the probability of hitting this intersection area when throwing a dart randomly within the board.

# To make things more interesting, Eric and Noah decided to ask you to write a Python function to solve the problem.

# INPUT:
# Eight integer numbers, 0 <= X1, Y1, X2, T2, X3, Y3, X4, Y4 <= 10, such that:
# (X1, Y1) is the bottom-left coordinate of the first rectangle;
# (X2, Y2) is the top-right coordinate of the  first rectangle;
# (X3, Y3) is the bottom-left coordinate of the second rectangle;
# (X4, Y4) is the top-right coordinate of the second rectangle;

# OUTPUT
# The probability of hitting the intersection area if a dart is thrown randomly within the 10x10 region.
# Your answer should be expressed as float number within the interval [0.0,1.0]
def answer(x1,y1,x2,y2,x3,y3,x4,y4):
    """
    this function takes 8 integers in which (X1, Y1) is the bottom-left coordinate of the first rectangle,
    (X2, Y2) is the top-right coordinate of the  first rectangle, (X3, Y3) is the bottom-left coordinate of the
    second rectangle, and (X4, Y4) is the top-right coordinate of the second rectangle and returns the probability
    within the interval [0.0,1.0] of hitting the intersection area if a dart is thrown randomly within the 10x10
    region
    """
    probability = 0.0        # declaring the variable probability to 0

    ButtonLeftX = max(x1, x3)   # The lower x coordinate of the intersection area by taking the max between x1 and x3
    ButtonLeftY = max(y1, y3)   # The lower y coordinate of the intersection area by taking the max between y1 and y3
    UpperRightX = min(x2, x4)   # The upper x coordinate of the intersection area by taking the max between x2 and x4
    UpperRightY = min(y2, y4)   # The upper y coordinate of the intersection area by taking the max between y2 and y4

    "calculating the area of the intersection between the two rectangles"
    area = max(0, UpperRightX - ButtonLeftX) * max(0,UpperRightY - ButtonLeftY)

    "the total area of the dartboard is 100 since  it is 10 by 10 and the area of a 10 by 10 rectangle is 100"
    DARTBOARDAREA = 100

    "calculating the probability of hitting the intersection area by dividing the intersection area by the total area"
    probability = area / DARTBOARDAREA

    return probability


