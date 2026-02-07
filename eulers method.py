import math

x = 0
y = 1
step = 0.5

def slope(x,y):
    return y ** (1/3)



for i in range(9):
    print("x:", x, "\t", end = '')
    print("y:", y, "\t", end = '')

    print("m = y'(xn, yn): ", slope(x,y) , "\t", end ='')
    print("step: ", step , "\t", end = '')
    y  += slope(x,y) * step
    print("y(n+1):", y, end = '')
    x += step
    print("")
    
