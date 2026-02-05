from library import *

numA = input("Type an integer: ")
numA = int(numA)

numB = input("Type another integer: ")
numB = int(numB)

ans1 = solveSlope(numA, numB)
print("x = : " + str(ans1))

ans2 = solveQuad(numA, numB)
print("C =: " + str(ans2))

