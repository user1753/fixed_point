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
    
def parseRoundType(str) :
    if not str.isdigit() :
        return (False, "Incorrect round type input : Non negative integer needed")
    roundType = int(str)
    if roundType > 3 :
        return (False, "Incorrect round type input : Integer should be less than 4")
    return (True, roundType)

def parseOperation(str) :
    if len(str) != 1:
        return (False, "Incorrect operation input")
    if str != '+' and str != '-' and str != '*' and str != '/' :
        return (False, "Incorrect operation input : only 4 types of operations(+, -, *, /)")
    return (True, str)
