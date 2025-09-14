import sys
import string
from round import *
from parse import *
from operation import *

precision = int(3)
pow10 = 10 ** precision

def complement2ToInt(num, totalBits) :
    if num >= (1 << (totalBits - 1)) :
        return num - (1 << (totalBits))
    return num
    
def doubPart(num) :
    num = abs(num) % pow10
    log10Num = 1
    while num >= 10 ** log10Num :
        log10Num += 1
    extraZeroes = '0' * (precision - log10Num)
    return extraZeroes + str(num)

def isOverflowed(num, totalBits) :
    if num >= (1 << totalBits) :
        return True
    return False

def printFrac10(num) : 
    intP = myIntDiv(num, pow10)
    doubP = doubPart(num)
    if intP == 0 and doubP == 0 :
        print(str(intP) + '.' + str(doubP))
    hiddenSign = ""
    if intP == 0 and result < 0 :
        hiddenSign = '-'
    print(hiddenSign, intP, '.', doubP, sep = "")

if len(sys.argv) != 4 and len(sys.argv) != 6 :
    sys.stderr.write("Incorrect number of arguments")
    sys.exit(1)

intBits, doubBits = parseStrBits(sys.argv[1])
if intBits == False:
    sys.stderr.write(doubBits)
    sys.exit(1)
totalBits = intBits + doubBits

isRoundType, roundType = parseRoundType(sys.argv[2])
if isRoundType == False :
    sys.stderr.write(roundType)
    sys.exit(1)

if len(sys.argv) == 4 :
    isHexNumber, num = parseHexStr(sys.argv[3])
    if isHexNumber == False :
        sys.stderr.write(num)
        sys.exit(1)
    if isOverflowed(num, totalBits) :
        sys.stderr.write("Too big integer : integer should be less than 2 ^ (A + B)")
        sys.exit(1)
      
    num = complement2ToInt(num, totalBits)
    result = round(roundType, num * pow10, (1 << doubBits), 10)
    printFrac10(result)

else :
    isOper, operType = parseOperation(sys.argv[3])
    if isOper == False :
        sys.stderr.write(operType)
        sys.exit(1)
    
    isHexNum1, num1 = parseHexStr(sys.argv[4])
    isHexNum2, num2 = parseHexStr(sys.argv[5])
    
    if isOverflowed(num1, totalBits) or isOverflowed(num2, totalBits) :
        sys.stderr.write("Too big integer : integer should be less than 2 ^ (A + B)")
        sys.exit(1)
    
    if isHexNum1 == False :
        sys.stderr.write(num1)
        sys.exit(1)
    if isHexNum2 == False :
        sys.stderr.write(num2)
        sys.exit(1)
    
    num1 = complement2ToInt(num1, totalBits)
    num2 = complement2ToInt(num2, totalBits)
    
    if operType == '/' and num2 == 0 :
        print("div_by_zero")
    else :
        result = operation(num1, num2, operType, doubBits, totalBits, roundType)
        result = complement2ToInt(result, totalBits)
        result = round(roundType, result * pow10, 1 << doubBits, 10)

        printFrac10(result)
