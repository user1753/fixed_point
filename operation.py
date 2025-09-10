from myIntDiv import *

def intoTotalBits(num, totalBits) :
    result = num % (1 << (totalBits))
    if result >= (1 << (totalBits - 1)) :
        return result - (1 << (totalBits))
    return result

def sum(num1, num2) :
    return num1 + num2

def diff(num1, num2) :
    return num1 - num2

def prod(num1, num2, doubBits) :
    return myIntDiv(num1 * num2 , (1 << doubBits))

def div(num1, num2, doubBits) :
    if num2 == 0 :
        return False
    return myIntDiv(num1 * (1 << doubBits), num2)

def operation(num1, num2, operType, doubBits, totalBits) :
    result = int(0)
    if operType == '+' :
        result = sum(num1, num2)
    if operType == '-' :
        result = diff(num1, num2)
    if operType == '*' :
        result = prod(num1, num2, doubBits)
    if operType == '/' :
        result = div(num1, num2, doubBits)
    return intoTotalBits(result, totalBits)
