import sys
import string
from round import *
from parse import *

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
    num = complement2ToInt(num, totalBits)
    result = round(num, roundType, doubBits)
    print(myIntDiv(result, pow10), '.', doubPart(result), sep = "")
