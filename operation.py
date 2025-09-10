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

def prod(num1, num2, totalBits) :
    return intoTotalBits(num1 * num2 >> totalBits, totalBits)

def div(num1, num2, totalBits) :
    if num2 == 0 :
        return False
    return intoTotalBits(myIntDiv(num1 * (1 << totalBits), num2), totalBits)

def operation(num1, num2, operType, totalBits) :
    if operType == '+' :
        return sum(num1, num2, totalBits)
    if operType == '-' :
        return diff(num1, num2, totalBits)
    if operType == '*' :
        return prod(num1, num2, totalBits)
    return div(num1, num2, totalBits)
