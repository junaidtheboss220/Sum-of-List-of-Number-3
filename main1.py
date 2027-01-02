n = int(input("Choose a number! "))
multiples = 0
for i in range (1,n):
    remainder = n % i
    if remainder == 0:
        multiples += 1
if multiples > 1:
    print(f"{n} is NOT a Prime Number")
elif n == 1  :
    print(f"{n} is NOT a Prime Number")
else: 
    print(f"{n} is a Prime Number")