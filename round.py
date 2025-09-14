def myIntDiv(num1, num2) : # my version of int(num1 // num2)
    if num2 == 0 :
        return False
    if num1 * num2 >= 0 :
        return abs(num1) // abs(num2)
    return -1 * (abs(num1) // abs(num2))

def roundTowardZero(num1, num2) :
    return myIntDiv(num1, num2)

def roundTowardNegInfinity(num1, num2) :
    supposedRes = roundTowardZero(num1, num2)
    if num1 - supposedRes * num2 >= 0:
        return supposedRes
    return supposedRes - 1

def roundTowardPosInfinity(num1, num2) :
    supposedRes = roundTowardZero(num1, num2)
    if supposedRes * num2 - num1 >= 0 :
        return supposedRes
    return supposedRes + 1

def roundTowardNearestEven(num1, num2, mod = 2) :
    supposedRes = roundTowardZero(num1, num2)
    digitForRound = myIntDiv(abs(num1) * mod, abs(num2)) % mod
    
    if digitForRound == mod // 2 :
        if (abs(num1) * mod) % abs(num2) == 0 :
            if supposedRes % 2 == 0:
                return supposedRes
            if num1 >= 0 :
                return supposedRes + 1
            return supposedRes - 1

    if digitForRound >= mod // 2 :
        if num1 >= 0 :
            return supposedRes + 1
        return supposedRes - 1
    return supposedRes

def round(roundType, num1, num2 = 1, mod = 2) :
    if roundType == 0 :
        return roundTowardZero(num1, num2)
    if roundType == 1 :
        return roundTowardNearestEven(num1, num2, mod)
    if roundType == 2 :
        return roundTowardPosInfinity(num1, num2)
    return roundTowardNegInfinity(num1, num2)
