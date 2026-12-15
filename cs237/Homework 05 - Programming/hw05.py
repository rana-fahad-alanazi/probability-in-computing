# Input
# The input consists of two parameters:
# - n: an integer representing the total number of distinct cards;
# - game: a list of pairs following the format $(integer, string)$ with at least $n$ pairs. The integer number in each pair represents the card value in the range from 1 to $n$. The string represents whether the card is discarded, \texttt{"discard"}, or returned to the deck, \texttt{"keep"}, after each draw.
# Output
# Your output must be a list of strings. Each string can be one of the possible values:
# - "higher": if the next card is more likely to have a higher value than a lower value.
# - "lower": if the next card is more likely to have a lower value than a higher value.
# - "impossible": when the previous cases don't apply.

def answer(n, game):
    """
    :param n: an integer representing the total number of distinct cards;
    :param game: a list of pairs following the format (integer, string) with at least n pairs. The integer
           number in each pair represents the card value in the range from 1 to n. The string represents whether
           the card is discarded, "discard", or returned to the deck, "keep", after each draw.
    :return:
    """
    tracker = list(range(1, n + 1))  # list of numbers that are in the cards
    result = []  # a list in which we keep the result of the predictions
    for integer, string in game:  # iterating through game
        if string == "discard":   # checking if we discard the card
            if len(tracker) <= 1: # checking if we do not have any cards left
                result.append("impossible")   # appending impossible to the list result if we don't have any cards left
            else:  # we keep the card
                if integer == min(tracker):  # checking if the card is the less one we have
                    result.append("higher") # we append higher to our list result since it is the min card
                elif integer == max(tracker): # checking if the card is the higher one we have
                    result.append("lower") # we append lower to our list result since it is the max card
                else: # the card is niether the min or the max
                    lowerCards = sum(1 for i in tracker if i < integer)  #counting the remining cards that are lower
                    higherCards= sum(1 for i in tracker if i > integer)  #counting the remining cards that are higher
                    if lowerCards > higherCards: # if we have less higher cards than lowest
                        result.append("lower")  # we append lower to our list result since the probablity of having a lower card is higher
                    elif lowerCards < higherCards: # if we have more higher cards than lowest
                        result.append("higher")  # we append higher to our list result since the probablity of having a higher card is higher
                    else: # if the higher and the lower cards are less
                        result.append("impossible")  # we append higher to our list result since the probablity of having a higher or lower card is the same
            tracker.remove(integer)
        elif string == "keep":     # checking if we keep the card
            if len(tracker) <= 1:  # checking if we do not have any cards left
                result.append("impossible") # appending impossible to the list result if we don't have any cards left
            else:   # we discard the card
                if integer == min(tracker): # checking if the card is the less one we have
                    result.append("higher") # we append higher to our list result since it is the min card
                elif integer == max(tracker): # checking if the card is the higher one we have
                    result.append("lower") # we append lower to our list result since it is the max card
                else: # the card is niether the min or the max
                    lowerCards = sum(1 for i in tracker if i < integer)  #counting the remining cards that are lower
                    higherCards = sum(1 for i in tracker if i > integer) #counting the remining cards that are higher
                    if lowerCards > higherCards: # if we have less higher cards than lowest
                        result.append("lower")  # we append lower to our list result since the probablity of having a lower card is higher
                    elif lowerCards < higherCards: # if we have more higher cards than lowest
                        result.append("higher")  # we append higher to our list result since the probablity of having a higher card is higher
                    else: # if the higher and the lower cards are less
                        result.append("impossible") # we append higher to our list result since the probablity of having a higher or lower card is the same
    return result  # returning the list of predictions (result)


