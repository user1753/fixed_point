def myIntDiv(num1, num2) : # my version of int(num1 // num2)
    if num2 == 0 :
        return False
    if num1 * num2 >= 0 :
        return abs(num1) // abs(num2)
    return -1 * (abs(num1) // abs(num2))
