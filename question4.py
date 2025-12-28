# Program to find the given number is prime or not
n=int(input("Enter any number: "))
for i in range(2,n):
    if(n%i)==0:
        print("The given number is composite")
        break
else:
    print("The given number is prime")