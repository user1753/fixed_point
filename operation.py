from myIntDiv import *

def intToComplement2(num, totalBits) :
    if num < 0 :
        num += (1 << totalBits)
    return num % (1 << totalBits)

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
    return intToComplement2(result, totalBits)
