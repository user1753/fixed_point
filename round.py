from myIntDiv import *
#myIntDiv(num1, num2) = int(num1 / num2)

precision = int(3)
pow10 = 10 ** precision

def roundTowardZero(num, doubBits) :
    return myIntDiv(num * pow10, 1 << doubBits)

def roundTowardNegInfinity(num, doubBits) :
    supposedRes = roundTowardZero(num, doubBits)
    if num * pow10 - supposedRes * (1 << doubBits) >= 0:
        return supposedRes
    return supposedRes - 1

def roundTowardPosInfinity(num, doubBits) :
    supposedRes = roundTowardZero(num, doubBits)
    if supposedRes * (1 << doubBits) - num * pow10 >= 0 :
        return supposedRes
    return supposedRes + 1

def roundTowardNearestEven(num, doubBits) :
    supposedRes = roundTowardZero(num, doubBits)
    digitForRound = myIntDiv(abs(num) * (10 ** (precision + 1)), 1 << doubBits) % 10
    
    if digitForRound > 5 :
        if num >= 0 :
            return supposedRes + 1
        return supposedRes - 1;
    if digitForRound < 5 :
        return supposedRes
    
    if supposedRes % 2 == 0 :
        return supposedRes
    if num >= 0 :
        return supposedRes + 1
    return supposedRes - 1;

def round(num, roundType, doubBits) :
    if roundType == 0 :
        return roundTowardZero(num, doubBits)
    if roundType == 1 :
        return roundTowardNearestEven(num, doubBits)
    if roundType == 2 :
        return roundTowardPosInfinity(num, doubBits)
    return roundTowardNegInfinity(num, doubBits)
