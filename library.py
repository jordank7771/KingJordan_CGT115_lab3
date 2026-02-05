import math

def solveSlope(a, b):
# A * x + B = 0
    b *= -1
    b /= a

#Returns x
    return float(b)

def solveQuad(a, b):
    exp = 2

# A^2 + B^2 = C^2
# ans = sqrt(C^2)
    quad = (a**exp) + (b**exp)
    ans =  float(math.sqrt(quad))

#Returns C
    return ans
