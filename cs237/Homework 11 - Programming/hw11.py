# Eric was playing Yahtzee with Noah, Quang, Annie and Steve, but he kept losing. Having returned
# home, Eric became interested in the dice that were used in the game.
# The dice has m faces: the first face of the dice contains a dot, the second one contains two dots,
# and so on, the m-th face contains m dots. Eric is sure that when the dice is tossed, each face appears
# with probability 1
# m . Also, he knows that each toss is independent from others. Let X be a random
# variable for the maximum number of dots he could get after tossing the dice n times. Help Eric write
# a Python function to compute V ar(X), i.e., the variance of X




def answer(m,n):
    # val0 is the probability function for the max value
    val0 = [((f / m) ** n - ((f - 1) / m) ** n ) for f in range(1, m + 1)] # calculating the probabilty function
    # val is the expected value of x
    val = sum((d * val0[d - 1]) for d in range(1, m + 1)) # calculating the expected value
    # val1 is the expected value of x squared
    val1 = sum(((k ** 2) * val0[k - 1]) for k in range(1, m + 1))
    # val2 is the variance
    val2 = val1 - (val ** 2) # caculating the variance
    return val2 # returning the variance




