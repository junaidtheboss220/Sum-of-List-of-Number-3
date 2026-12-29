"""
2 factorial ---> 2!
2! = 1x2 = 2
3! = 1x2x3 = 6
4! = 1x2x3x4 =24
"""
factorial = 1
n = 4
i = 1
while n >= i :
    factorial *= i
    i+=1
print (factorial)