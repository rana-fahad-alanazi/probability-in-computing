# You give your friend Steve some arrays of 1's and 0's and ask him to sort the elements in ascending order.
#  Unfortunately, Steve doesn't know any sorting algorithms, so he resorts to a very inefficient method:
#     - Each round, pick two distinct elements $a$ and $b$ in the array, where $a$ comes before $b$
#     - If $a$ is larger than $b$, swap the two elements
#     - Continue these rounds until the entire array is sorted
# In this programming assignment, you will write a Python code that will tell the expected number of
# rounds Steve will take to sort a random binary array of size $n$.
# In other words, given a binary array $a$ (all elements of the array are 0 or 1) of length $n$,
# what is the expected number of rounds Steve will take before the array becomes sorted?

def answer(a):
    # write your code solution here
    result= 0
    zeroes= len(a) - sum(a)
    wrongOnes= 0
    wrongZeroes = 0
    n = len(a)
    for i in range(zeroes):
        if (a[i] == 1):
            wrongOnes += 1
    for i in range(zeroes, len(a)):
        if (a[i] == 0):
            wrongZeroes += 1
    answer =[1/((wrongOnes-i)*(wrongZeroes-i)) for i in range(wrongZeroes)]
    result= n * (n-1) * sum(answer) /2





    return result











