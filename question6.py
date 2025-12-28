# Write a program to calculate the factorial of a given number using for loop.
# 5!=1*2*3*4*5
n=int(input("Enetr any number"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(f"The factorial of {n} is {fact}")
