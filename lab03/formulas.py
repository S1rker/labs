import sys
import random as rand

# Adds only the negative numbers in the list and returns their sum
def add(values):
    sum = 0
    for num in values:
        if num < 0:
            sum += num
    return sum

# Sums positive and negative numbers separately, returns their total if non-negative, else returns 0
def subtract(values):
    negsum = 0
    sum = 0

    for num in values:
        if num < 0:
            negsum += num
        else:
            sum += num
    
    if sum == 0:
        return 0
    else:
        return negsum + sum

# Multiplies all non-zero numbers in the list and returns the product
def multiply(values):
    sum = 1
    for num in values:
        if num == 0:
            pass
        else:
            sum *= num
    return sum

# Divides 1 by each number in the list sequentially, handles division by zero
def divide(values):
    if not values:
        print("No values to divide")
        sys.exit()
    result = values[0]
    for num in values[1:]:
        if num == 0:
            print("cannot divide by zero")
            sys.exit()
        result /= num
    return result

# Randomly selects and returns an element from the list
def choose(values):
    rand.seed()
    num = rand.randrange(len(values))
    return values[num]

# If run as a script, calls choose() function with example values
if __name__ == '__main__':
    print(divide([2, -3.5, 2.5, -1.5]))