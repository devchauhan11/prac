import random
d={}


while True:
    menu ="""
      Enter 1 for signup
      Enter 2 for login
      Enter 3 for forget-password
      Enter 4 for exit
"""


choice = int("enter your choice :")

if choice ==1:
    name=input("Enter your name :")
    Email=input("Enter your Email id:")
    mno=int(input("Enter mobile no :"))
    passwd=input("enter your password")
    cpasswd=input("Enter password again for confirm :") 



    if passwd==cpasswd:
        print("signup successfully!!")
    else:
        print("password does not")


d['name']=name
d['Email']=Email
d['mno']=mno
d['passwd']=passwd
if choice==2:
    name=input("Enter your name:")
    Email=input("Enter your Email")

if name==d['name'] and Email==d['Email']:
    print("login successfully!!")

else:
    print("your credential is not match!!")









