# User input for number of rows
# rows = int(input("Enter the rows:"))
# Outer loop will print number of rows
# for i in range(1,rows+1):
# Inner loop will print number of Astrisk
    # for j in range(i):
    #  print("*",end = '')
    # print()
# number print kar ne ke liya 
# rows = int(input("enter the rows:"))
# for i in range(1,rows+1):
    # for j in range(i):
        # print(i,end='')
    # print()
# for letter in "Python": # First Example
#  if letter == "h":
#   continue
# print ("Current Letter :",letter)
# import numpy as np
# x=np.array([2,3])
# y=np.array([7,8])
# sum=np.add(x,y)
# print(sum)
# a = "123"
# b = 2.34
# print(type(a))
# print(type(b))
# a = float(a)
# print("after conversion",type(a))
# c = a+b
# print(c)
# print(type(c))
#write a program to display a person's name,age and
#address in three different line.
# name  = "bindas "
# age  = 25
# address  = "23/23 pratap nager"
# print(name)
# print(age)
# print(address)

# write a program to swap two variables.
#methed1
# x = 23
# y = 22
# temp = x 
# print(temp)
# x = y
# print(x)
# y = temp
# print(y)
# print("value of x is",x)
# print("value of y is",y)
# mathed2
# a = 20
# b = 30
# # left,right = right 
# a,b = b,a
# print(b)
# print(a)

# write a convrrt a float into integer.
# x = 12.5
# print(type(x))
# x = int(x)
# print(type(x))
# print(x)

#write a program to takr details from a student for id-card and then print it in defferent line
# print("student identity card")
# name = input("enter the name of student:")
# greade = input("enter the grade of the student:")
# age = int(input("enter the age of student:"))
# email  = input("enter the email of student :")
# ph_no = input("enter the phone number of the student:")
# print("student identity card")
# print(name)
# print(greade)
# print(age)
# print(ph_no)
# write a user input as integer then convert it float
# a = int(input("enter a number here:"))
# print(a)
# print(type(a))
# a = float(a)
# print("after conversion",a)
# print(type(a))

#  comprision oprater
#print(8%3)
# print(30/2)
# print(2**10)
# print(3>2)
# print(3<2)
# print(3==3)
# print(3==2)
# print(3==4)
# print(3!=3)
# print(3!=5)
# print(2>=2)
# print(2>=4)
# print(2>=1)
# logical opratier
# print(3>4 or 3<4)
# print(not(3>4 or 3<4))
# print(3>4 and 3<4)
# print(not(3>4 and 3<4))
# assignment opratoer
# identi oprater 
# a = 1234
# b = "1234"
# print(a is b)
# a = 1235
# b = 1235 
# print(a is b)
# a = 1234 
# b = 1234 # es ko str m karge to true aayrga "1234"
# print(a is not b)
# bit wise oprater
# print(bin(10))
# print(bin(15))
# a = 10 # and oprasan 
# b = 8
# print(a & b) # AND OPRATR..
# OR OPRATER
# a = 10
# b = 8
# print(a | b) 
# xoR oprater
# a = 10
# b = 8
# print(a ^ b)
# a = 10
# b = 8
# print(10>>2)
# print(10>>1)

# print(10<<2)
# membership oprater in oprater 
# a = "pratap"
# print("s" in a)# es ka matlb m s ko sercg kar rha hu ki a kr and hai kya 
# print("p" in a)
# not in 
# print("p" not in  a )
# print("s" not in a)
# marks = 87
# ATM Project in Python

# =========================
# ATM PROJECT IN PYTHON
# Account Holder Name : Pratap
# =========================

# Account Details
# account_holder = "Pratap"
# pin = 1234
# balance = 5000

# print("")
# print("   WELCOME TO ATM MACHINE   ")
# print("")

# PIN Check
# user_pin = int(input("Enter Your ATM PIN : "))

# if user_pin == pin:
#     print("\nLogin Successful")
    
#     while True:
#         print("\n============================")
#         print("ATM MENU")
#         print("============================")
#         print("1. Check Balance")
#         print("2. Deposit Money")
#         print("3. Withdraw Money")
#         print("4. Account Holder Name")
#         print("5. Exit")
        
#         choice = int(input("Enter Your Choice : "))

#         # Check Balance
#         if choice == 1:
#             print("\nYour Current Balance is : ₹", balance)

#         # Deposit Money
#         elif choice == 2:
#             deposit = int(input("Enter Deposit Amount : ₹"))
#             balance = balance + deposit
#             print("\nMoney Deposited Successfully")
#             print("Updated Balance : ₹", balance)

#         # Withdraw Money
#         elif choice == 3:
#             withdraw = int(input("Enter Withdraw Amount : ₹"))

#             if withdraw <= balance:
#                 balance = balance - withdraw
#                 print("\nPlease Collect Your Cash")
#                 print("Remaining Balance : ₹", balance)
#             else:
#                 print("\nInsufficient Balance")

#         # Account Holder Name
#         elif choice == 4:
#             print("\nAccount Holder Name :", account_holder)

#         # Exit
#         elif choice == 5:
#             print("\nThank You For Using ATM")
#             break

#         else:
#             print("\nInvalid Choice, Try Again")

# else:
#     print("\nWrong PIN Entered")
# nafs statment 
# marks = 96
# if marks >=80:
#     print("you will get a new phone")
#     if marks >=95:
#         print("you can go to a trip")
# else:
#     print("no phone for a month")
#one statment 
# marks = 97
# if marks>=90: print("you will het a new phone")
# short hand if else statment
# marks = 90
# print("you will go to a trip") if marks >=90 else print("no phone for a month")
#problem solveing
# num = int(input("enter a number here: "))
# if num >0:
    # print("it is positive")
    # even number abd odd number 
num = int(input("enter a number here: "))
if num % 2 ==0:
    print("it is an even number")
else:
    print("it is sn odd number")