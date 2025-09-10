import string

def parseStrBits(str) :
    numList = str.split(sep = '.')
    if len(numList) != 2 :
        return (False, "Incorrect A.B input : Only 2 integers needed")
    A = numList[0]
    B = numList[1]
    if not A.isdigit() or not B.isdigit() :
        return (False, "Incorrect A.B input : Non negative integers needed")
    A = int(A)
    B = int(B)
    if A == 0 :
        return (False, "Incorrect A.B input : First interger should be bigger than 1")
    if A + B > 32 :
        return (False, "Incorrect A.B input : Too much bits")
    return (A, B)
