from myIntDiv import *

def intoTotalBits(num, totalBits) :
    result = num % (1 << (totalBits))
    if result >= (1 << (totalBits - 1)) :
        return result - (1 << (totalBits))
    return result

def sum(num1, num2, totalBits) :
    return intoTotalBits(num1 + num2, totalBits)

def diff(num1, num2, totalBits) :
    return intoTotalBits(num1 - num2, totalBits)
