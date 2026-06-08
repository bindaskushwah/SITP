# # fruits list
# fruits =["mango","apple","banana",12,14,45,10]
# print(fruits)
# print(type(fruits))


# # slicing list
# a = ["army","police","techer","eng"]
# print (a[2])
# print(a[1:3])
# print(a[:2])
# print(a[1:])
# print(a[::2])
# print(a[-3:-1])
# print(a[::-1])



# List iteration 

# iteration using for loop
# a = ["hulk","thor","shipt","hero","honda"]
# for i in a:
#     print(i)

# ramge and length function
# for i in range(len(a)):
#     print(a[i])

# while loop in lists
i = 0
# while i <(len(a)):
#     print (a[i])
    # i +=1
# short hand for loop
# [print(i) for i in a]

# list function 
# a = ["hulk","thor","shipt","hero","honda","hero"]
# print(a)
# lenght of a list
# print(len(a))

# count an occurence of a particular element
# print(a.count("hero"))
# to add to list 
# a.append("siwpt")
# print(a)

# add to specifc location
# a.insert(1,"bindas")
# print(a)

# remove from a list
# a.remove("hulk")
# print(a)

# remove from a certain location
# print(a.pop(1))
# print(a)

# List function >>>>>
# a = ["hulk","thor","shipt","hero","honda","hero"]
# b =[]
# print(b)
# b = a.copy()
# print(b)

# to access An element
# print(a.index("shipt"))

# to entend the list
# c = ["bindas","chintu"]
# a.extend(c)
# print(a)

# reverse the list
# a.reverse()
# print(a)

# sort the list
# d = [9,7,5,2,4,3,1,6,8]
# d.sort()
# print(d)
# a.sort()
# print(a)

# List comprehension
# l1 = [20,30,40,50,60]
# l2 = []
# for i in l1:
#     if i >45:
#         l2.append(i)
# print(l1,"\n",l2)      
# l3 = [i for i in l1 if i > 45]
# print(l3) 

# problem solving
# a = ["ross","bindas","pratap","chintu"]
# write a program to swap a new value forth position.
# a[0],a[3]=a[3],a[0]
# print(a)

# write a program to add a new value at second position.
# a.insert(1,"ram")
# print(a)

# delete a value fro 3rd
# a.pop(2)
# print(a)

# multiply all the number in the list
b = [13,7,12,10]
# mul = 1
# for i in (b):
#     mul*=i
# print(mul)
b.sort()
print(b)
# the arrange an asanding ouder list
print("the largest value in the given list is",b[-1])
print("the smallest value in the givrn list is",b[0])
