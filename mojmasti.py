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

# # PIN Check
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





# num = int(input("enter a number here up to 5 digits:"))
# if num>=0 and num<=9:
#     print("it is a single digit number")
# elif num>=10 and num<=99:
#     print("it is a double digit number")
# elif num>=100 and num<=999:
#     print("it is a three digit number")
# elif num>=1000 and num<=9999:
#       print("it is a four digit number")
# else:
#     print("it is a five digit number")



#loop and type 
# for loop 
# for i in range(1,7,2):
    # print(i)
# num = int(input("enter a number  digits:"))
# for i in range(1,11):
    # print(num,"x",i,"=",num*i)
    
    
    #while loop
# n= 0
# while n<=10:
    # print(n)
    # n+=2
    
# n =1
# a =int(input("enter a number here up to 5 digits:"))
# while n<=10:
    # print(a, "x",n,"=",n*a)
    # n+=1
    
#while true
# while True:
#     num1 =int(input('enter a number heere:'))
#     num2 = int(input('enter another number here:'))
#     print(num1+num2)
#     repeat = input('do you want to stop the program:')
#     if repeat == "yes":
#         break



# nested loop
# for i in range(1,4):
#     for j in range(1,11):
#         print(j)
#         print()
        
        
# for i in range (1,6,):
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()


# for i in range(1,6):
    # print("* " * i)
    
# for loop  with conditional statement

        
# for i in range(1,11):
#     if i == 3:
#         print("add this song to the favrt")
#     else:
#         print(i)

# break abd continue statement
# for i in range(1,11):
#     if i == 5:
#         continue
#     else:
#         print(i)
        
        # breck statment
# break abd continue statement
# for i in range(1,11):
#     if i == 7:
#         break
#     else:
#         print(i)
# print("thanks you")
        
# problem solving
# 1 se 50 tak evan number and odd number 
# sum  = 0
# for i in range(1,51):
    # if i %2 ==0:
        # sum += i
# print("the sum of all the even number up to 50 is ",sum)


# squared numbers;
# for i in range(1,21):
    # print(i,i**2)
 
 
 #10 odd number using while loop
# sum = 0
# n = 0
# while n <=20:
    #  if n %2 !=0:
        #  sum+=n
    #  n +=1
# print('the sum of first 10 odd number is',sum)


# 8 our 12 se remander number 100
# for i in range(1,100):
    # if i % 8 ==0 and i % 12 == 0:
        # print(i)


# moll bill 
# while True:
#     name = input("enter custemer name:")
#     total = 0
    
#     while True:
#         print("enter the amount and quantity")
#         amount = float(input("enter amount:"))
#         quantity = float(input("enter quantity"))
#         total += amount * quantity
#         repeat = input('do you want to add more item?(yes/no):')
#         if repeat == "no" or repeat == "No":
#             break
#         print("-"*40)
#         print("name",name)
#         print("amount to be paid: ", total)
#         print("-"*40)
#         print("************happy shoping********")
#         repeat1 = input(" do you want to go to customer?(yes/no):")
#         if repeat1 == "no" or repeat == "No":
#             break


# ***** 
# for i in range (1,6,):
#     for j in range(1, i+1):
#         print('*', end=" ")
#     print()
#

# 1 se 5 tak 

# for i in range (1,6,): # row 
#     for j in range(1, i+1): # columns
#         print(i, end=" ")
#     print()




# oulta count 

# for i in range (1,6,):
#     for j in range(6, i,-1):
#         print(i, end=" ")
#     print()
    
# for i in range (1,6,):
#     for j in range(6, i,-1):
#         print(j, end=" ")
#     print()

# for i in range (1,6,):
#     for j in range(5, i,-1):
#         print(" ",end=" ")
#     for k in range (i):
#         print("*", end= " ")
#     print()

# for i in range (1,6,):
#     for j in range(i, 0,-1):
#         print(j, end=" ")
#     print()
# for i in range (1,6,):
#     for j in range(1, i+1):
#         print('*', end=" ")
#     print()
# for i in range(5,0,-1):
#     for k in range(0,i-1):
#         print("*", end= " ")
#     print()
# string function
# for i in range(1,11):
#     for j in range(1,i+1):
#         print(i*j, end= " ")
#     print()


#string manipulation
# a = "hello world"
# # print(type(a))
# print(a)
# # length 
# print(len(a))
# # count
# print(a.count("o"))
# #upper
# print(a.upper())

# #.lower
# print(a.lower())

# #.imdex
# print(a.index("w"))
# #.capitalize
# print(a.capitalize())
# #.casefold
# print(a.casefold())
# #.find
# print(a.find("w"))
# #.format
# print(a.format())
# # lower case
# print(a.casefold())
# #.c
# # variable in side a string
# name = "bindas"
# b = " my name is ",name
# print(b)


# string function 9 
# a = "hello"
# b = "123Hello"
# c = "123456"
# d = "HELLO"
# e = " "
# f = "Hellow 123"
# g = "1.234"
# alpha numroc
# print(a,a.isalnum())
# print(b,b.isalnum())
# print(c,c.isalnum())
# print(f, f.isalnum())


#  is alpha return 
# print(a,a.isalpha())
# print(b,b.isalpha())
# decmals of character
# print(a,a.isdecimal())
# print(c,c.isdecimal())


#is degit
# print(g,g.isdigit())
# print(c,c.isdigit())
# print(b,b.isdigit())

#numeric number
# print(b,b.isnumeric())
# print(c,c.isnumeric())

#lower cuse 
# print(a,a.islower())
# print(d,d.islower())



# # istitle
# print(d,d.istitle())
# print(f,f.istitle())


#endswith string
# a = "bindas kushwah"
# print(a.endswith("h"))
# print(a.endswith("s"))


#startswith
# print(a.startswith("b"))

#split
# a = "#OOFD#BRB#ERT#DSA#EWQ"
# b = "hello.my name is bindas.i am 24 year old"
# print(a.split('#'))
# print(b.split('.'))


#ljust

# a = "bindas kusshwah"
# x = a.ljust(20)
# print(x,"is my name")



#replece
# a = "my mane is bindas"
# print(a)
# print(a.replace("bindas","reena kushwah"))
# string slicing
# a = "Harry potter and the goblet of fire"
# print(a)
# print(a[0:5])



# fibonacci series
# a = 0
# b = 1
# n = int(input("enter a number here:"))
# if n == 1:
#     print(1)
# else:
#      print(a)
#      print(b)
# for i in range (2,n):
#     c = a+b
#     a = b
#     b = c
#     print(c)



# #string slicing
# a = "Harry potter ad thr Goblet of fire"
# print(a)
# b = "0123456789"
# print(b)
# print(b[::2])
# print(b[:7:2])
# print(b[::-1])



# # if number is prime or not
# num = int(input("enter a number here:"))

# if num <= 1:
#     print("it is not prime number")
# else:
#     for i in range(2,num):
#         if num% i == 0:
#             print("number is not a prime")
#             break
#     else:
#         print("it is a prime number")


    
# check  for palinderome
# num = int(input("inter a number here:"))
# temp = num
# rev = 0
# while num >0:
#     dig = num%10
#     rev = rev*10 + dig
#     num = num // 10
# if rev == temp:
#     print("it is palindrome")
# else:
#     print("it is not palindrome")

# aera colcuet 
print("********AREA CALCULATER*****")
while True:
         print("""press 1 to get the area od square
      press 2 to get the area of rectangle
      press 3 ti get the area of circle
      press 4 to get the area of triannle""")
choice = int(input("enter a number between 1-4:"))

if choice == 1:
    side = float(input("enter the lenath of one side:"))
    area = side**2
    print("the area of square is",area)
elif choice ==2:
    length = float(input("enter the length of the renge:"))
    
    
    
