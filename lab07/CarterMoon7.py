def power(x,y):
    # Base case: when y <= 0, return 1.
    if y > 0:
        # Recursive step: multiply x by x^(y-1) until y reaches 0.
        return x * power(x, y-1)
    else:
        return 1
        
        
def cat_ears(n):
    # Uses recursion: for n>0 add 2 and recurse on n-1; otherwise 0.
    if n > 0:
        return 2 + cat_ears(n-1)
    else:
        return 0

def alien_ears(n):
    if n >= 1:
        # Even-numbered aliens have 2 ears; odd-numbered aliens have 3 ears.
        # This sums the ears for aliens 1..n using recursion.
        if n % 2 == 0:
            return 2 + alien_ears(n-1)
        elif n % 2 != 0:
            return 3 + alien_ears(n-1)
    else:
        return 0
    

if __name__ == '__main__':
    #print(power(2,3))
    #print(power(-2,3))
    #print(power(1,5))
    #print(cat_ears(0))
    #print(cat_ears(1))
    #print(cat_ears(2))
    # Example outputs for alien_ears
    print(alien_ears(1))
    print(alien_ears(2))