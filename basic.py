print("hello world")

print(10,20,30,sep='%')
bool=(11>10)
print(bool)
# VARIABLE -- variable are containers for sorting data values.
#a varibale name connot start with a leatter or the underscore
# A varibale name cannot with start 

myvar = "john"
my_var = "john"
_my_var = "john"
MYVAR = "john"
myvar2 ="john"
# print ()patty flexel  you can 

print(34)
print("salman khan")
#print (salman khan)
print("pratap",23,56,5,True)
print("pratap",56,"radhika")

print("hello,kha se ho aap",end="")
print("main jaipur se hu")

print("hello",end="-")
print("woeid")
print("hello"); print("hoe you"); print("1234")
print("x,y,z")
# dynamice typing --- c,c++ languge you have tell the datatype before giving value to 
# int a = 20
x = 56 
print(x)
print(type(x))
#dyn
a = 45 
print(a)

a = "divya"
print(a) 
a =int('5')
print(a)
print(type(a))

x,y,z = "apple","orange","banana"
print(x)
print(y)
print(z)
x = y= z = "orange"
print(x)
print(y)
print(z)

#unpack a collection
a = ["pratap","apple","juice"]
x,y,z = a
print(x)
print(y)
print(z)
#tuple unpack
x = (3,4,5)
a,b,c = x
print(a,b,c)
#string unpack
name = "ABC"
a,b,c = name
print(a,b,c)
x = "python"
y = "is"
z = "good"
print(x,y,z)
#casting --if you want to spic
x =int (3)
y =float (3)
z = str(3)
print(x)
print(y)
print(type(z))

#type conversoino

print(6+5.8)
print(type(5),type(5.8))

#2 explicit type convrsion --
x = float(20)
print(x)

## user input -- 
a = input("Enter your name : ")
b = input ("eantr your age : ")
print(a)
print(b)
a = input("what is your name:")
b = input("what is your age :")
print(a)
print(b)
a = int(input("enter a first number : "))
b = int(input("enter a second number : "))
c = a+b 
print(c)

#static vs dyanmic softwer--
name = input("apna naam batao:")
print("hello", name)
a = int(input("enter a number:"))
b = int(input("enter a second number :"))
sum = a+b
print("total =",sum )

a = 20
b = 12
c = 30

a,b,c = c,a,b
print("A:",a)
print("B:",b)
print("C:",c)

#string rule--
#1 sequence of character inside
a = 'hello'
print(a)

b = "python is good "
print(b)
c = '''hey how you sb badiya main think hu'''
print(c)

#string  
name = "bindas"
print("my name is :-",name)
print("type of y variable:-",type(name))# type function chrck karne ka kaam aata hai 
print("len od my string")
upper_case = name.upper()
print("upper case:-",upper_case)
lower_case = upper_case.lower()
print("lower case :-",lower_case)
name = "bindas"
print(name.casefold())
name = "div"
print(name.title())
print(name.capitalize())

company_name = "upflairs"
print(len(company_name))
# print(company_name.str())
# intro = hello hii kase ho # task3
company_name = "upflairs"
print(company_name[0])
print(company_name[7])
print(company_name[-1])
print(company_name[0:3])
#  company name task 4 revse the strig
# str str


# name  = 'bindas'
# name = "bindas" ## task 5
# intro.string
name = "bindas "
address = "karauli"
print(f"my name is{name}and i from {address}")
