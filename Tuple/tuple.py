# a = "apple","mango","banana"
# print(type(a))

# b = ("bindas",)
# print(type(b))

# slicing and iteration in tuple
# a = ("oneplus","vivo","redmi","apple","samsamg")
# print(a[1:3])
# print(a[:3])

# with for loop
# for i in a:
    # print(i)
    
# range and length
# for i in range(len(a)):
    # print(a[i])

# along wit while loop
# i = 0
# while i < len(a):
    # print(a[i])
    # i+=1
    
#
# # conversion of tuple and tuole function
# a = ("apple","oneplus","nokia","redmi")
# print("after conversion",type(a))

# a = list(a)
# print("after conversion",type(a))
# a.append("vivo")
# print(a)
# a = tuple(a)
# print(type(a))
# print(a)

# a = ("apple","oneplus","nokia","redmi")
# print (a.count("redmi"))
# print("The index of redmi is", a.index("redmi"))

# problem solving
import json
# student_data = {"name":"david","age":23,"marks":87}
# print(type(student_data))
# data = json.dumps(student_data)
# print(data)
# print(type(data))

# student_data = {"name":"david","age":23,"marks":87}
# print(student_data["age"])
# data = json.load(student_data)
# print(data["age"])

# PRETTY PRINT FOLLOWING jdon data
# student_data = {"name":"david","age":23,"marks":87}
# data = json.dumps(student_data,indent=4,separators=(",","="))
# print(data)


# sort the following json keys and write then into a file.
# f = open("demo.json","w")
# data = json.dumps(student_data,indent=4,sort_keys=True)
# f.write(data)
# print("the data has been added to the file")

# access the nested key "marks" from the following nested data
student_data = """{"student":
{"grade":
{"name":"david","marks":87}}}"""
data = json.loads(student_data)
print(data["student"]["grade"]["marks"])