import sys
import string
from parse import *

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
