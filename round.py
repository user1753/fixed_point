precision = int(3)
pow10 = 10 ** precision

def roundTowardZero(num, doubBits) :
    return myIntDiv(num * pow10, 1 << doubBits)

def roundTowardNegInfinity(num, doubBits) :
    supposedRes = roundTowardZero(num, doubBits)
    if num - supposedRes * (1 << doubBits) >= 0:
        return supposedRes
    return supposedRes - 1

def roundTowardPosInfinity(num, doubBits) :
    supposedRes = roundTowardZero(num, doubBits)
    if supposedRes - num * (1 << doubBits) >= 0 :
        return supposedRes
    return supposedRes + 1
