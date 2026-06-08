# print("hello world") # string 
# print(100) # integer 
# print(3.14) # float

# 02 data types  

# name = "alice" 
# print(name, type(name)) 

# age = 40
# print(age, type(age))
# marks = 85.5
# ismale = False 
# lst = [1,2,3]
# print(marks, type(lst))
# tup = (1,2,3)
# print(tup, type(tup))
# dct = {"name":"alice", "age":40}
# print(dct, type(dct))
# set1 = {1,2,3,3}
# print(set1, type(set1))

# 03 variables legal and illegal names:

# firstname = "alice" # simple case
# FirstName = "alice" # pascal case 
# firstName = "alice" # camel case 
# first_name = "alice" # snake case 
# name1 = "alice" # number case 

# 04 input output: type casting : implicit and explicit age = int("89") 
# age = int(input("enter your age: "))  # explicit type casting
# print("hello", age , type(age) ) 

# number = 10 + 10.5
# print(number, type(number)) # implicit type casting

# 05 type conversion: type casting:  type constructor:

# age = int("89")
# print(age, type(age)) 

# # age = float("89.88")
# # print(age, type(age))

# isfullname = bool("67")
# print(isfullname, type(isfullname)) 

# tup = (1,2,3)
# lst = list(tup)
# print(lst, type(lst))

# tup2 = tuple([1,2,3])
# print(tup2, type(tup2))

# 06 list 

# lst = []
# lst.append(1)
# lst.append(2)
# lst.append("hello world")
# lst.append(3.14)
# lst.insert(1, "alice")

# lst2 = [1,2,3]
# lst.extend(lst2)
# lst.extend(["atif","ayesha","anam"])

# lst.pop(0)
# lst.remove("alice") 

# lst.clear() 

# del lst 

# print(lst)

# 07 loops  for loop , while loop;

# for z in range(1,500,5):
#     print(z)

# i = 0 
# while i < 500:
#     print(i)
#     i += 5

# 08 loops + list 

# list = [1,2,3,4,5] find 5 numbers in list

# lst = [1,2,3,4,5]
 
# for i in lst:
#     print(i)
#     if i == 6:
#         print("number is available")
#     else:
#         print("number is not available")

# class1 = ["asma","ayesha","anam","atif"]

# for name in class1:
#     if name == "ayesha":
#         print("name is available")
# else:
#     print("name is not available")

# name = "ayesha" # assignment operator
# if name == "ayesha": # comparison operator

# class1 = ["asma","ayesha","anam","atif"]
# isnamehere = False

# for name in class1:
#     if name == "amna":
#         isnamehere = True
#         break

# if isnamehere == True:
#     print("name is available")
# else:    
#     print("name is not available")

# lst =[ "atif", "ayesha", "anam", "asma" ]

# if "asma" in lst:
#     print("name is available")
# else:
#     print("name is not available")

# 09 tuple 

tup = (1,2,3,4,5)

# tup.append(6)
# print(tup) 

# lst = list(tup)
# lst.append(6)
# lst.clear()
# tup = tuple(lst)
# print(tup)

# tup = (2,)
# print(tup, type(tup))

# tup= (1,2,3,4,5)

# lst = list(tup) 
# lst.append(10)
# tup = tuple(lst)
# print(tup)

# 10 dictionary 

dct = {"name":"alice", "age":40, "marks":85.5} 

# print(dct["marks"])

# dct["name"] = "ayesha"
# print(dct)

# dct.update({"education":"BSCS"}) 
# print(dct)

# dct.pop("marks")
# print(dct)

# dct.remove("age")
# print(dct)

# print(dct.keys())
# print(dct.values())

# print(dct["name"], dct["age"], dct["marks"])

# del dct

# dct.clear()
# print(dct) 

####  primitive non primitive data types // pass by reference and pass by value /// 

# a = 10 
# b = a 
# print(a, b)

# a = 40
# print(a, b)

# c = [1,2,3]
# d = c
# print(c, d)

# c.append(4)
# print(c, d)

# 11 list comprehension 

# lst = [1,2,3,4,5]

# lst2 = [] 
# for i in lst:
#     lst2.append(i**2)

# lst2 = [i**2 for i in lst]

# lst2 = [] 
# for i in lst:
#     if i % 2 != 0:
#         lst2.append(i)

# lst2 = [i for i in lst if i % 2 == 0 ] 

# print(lst2)

# 12 functions  

# def s():
#     print("hello world")

# s()

# def add(a = 10,b= 20): # default parameters
#     print(a+b)

# add(20,20) 




# def sp(a, b , *c):
#     print(a + b + c[1] + c[0]) 
# sp(1,2,3,4 )

# def ab(a,**b):
#     print(a + b["age1"] + b["age2"])

# ab(10, age1 = 20, age2 = 40) 

# def add():
#   print("hello world 1")
#   return "hello world"
#   print("hello world 2")

# print(add()) 


# recursion 

# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * factorial(n-1) 

# number = int(input("enter a number: "))
# print(factorial(number))

# 5! = 5 * 4 * 3 * 2 * 1 = 120


# def add():
#     pass
# add()

# def add(a, b):
#     return a + b
# print(add(10,20))

# def sp(a):
#     print(a)
# sp(5)

# square = lambda x : x 
# print(square(5))

# add = lambda x,y : x**2 + y**2
# print(add(5,5))

# 13 decorators

# def decorate(func1): 
#     def inner():
#         print("this is before function execution")
#         func1()
#         print("this is after function execution")
#     return inner

# @decorate
# def show():
#     print("this is show function")
# show()

# 14 OOP 

# class Employee: 
#     x = 10 

# emp1 = Employee() 
# print(emp1.x) 

# class Employee:
#     def show(self):
#         print("this is show method")

# emp1 = Employee()
# emp1.show()

# class Employee:
#     def __init__(self,salary,name, age): # constructor
#         self.salary = salary
#         self.name = name
#         self.age = age

#     def show(self, id):
#         print(f"employee name is {self.name} and salary is {self.salary} and id is {id} and age is {self.age}")

# muneeb = Employee(50000, "muneeb", 30)
# muneeb.show(1200)

# abbas = Employee(860000, "abbas", 40)
# abbas.show(1201)


class Employee:
    def show(self):
        print("this is show method")

class Manager(Employee):
    def manage(self):
        print("this is manage method")

class Developer(Manager):
    def develop(self):
        print("this is develop method")

emp1 = Manager()
emp1.show() 
emp2 = Developer()
emp2.show() 
























































