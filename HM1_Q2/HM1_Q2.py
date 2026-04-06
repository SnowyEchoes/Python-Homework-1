
import random
import math

def mean(x,y) :

    z = sum(x)
    mn = z/y

    print(f"Mean = {mn}")

    return mn

def sum_of_squared_diffs(v,r) :

    mn = mean(v,r)
    t = 0
    for i in v :
        sqdi = i - mn
        t += sqdi ** 2

    print(f"Sum of squared diffs = {t}")

    return t


def standard_deviation(u,i) :

    p = sum_of_squared_diffs(u,i)
    variance = p / i

    StandardDeviation = math.sqrt(variance)

    print(f"Standard deviation = {StandardDeviation}")

    #return StandardDeviation


while True :



    #N = int(input('Enter amount of numbers to get the standard deviation for, or enter nothing to end: '))

    N = input('Enter amount of numbers to get the standard deviation for, or enter nothing to end: ')

    if  N == '' :
        break

    N = int(N)

    numbers = [random.randint(1, 100) for _ in range(N)]

    m = len(numbers)
    
    #m = 6

    print("The random numbers : ",numbers)

    print("The length of the random numbers : ",m)

    #numbers = [1,2,3,3,9,10]

    #print(mean(numbers,m))

    #print(sum_of_squared_diffs(numbers,m))

    standard_deviation(numbers,m)

    print('')




