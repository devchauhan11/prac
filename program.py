number = int(input("enter the number "))
prime=0
i=1
for i in range(1,number):
 if(number%i==0):
    prime=prime+1

if(prime==2):
    print("number is prime number")

else:
    print("not prime")

