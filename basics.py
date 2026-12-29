# #basics of python

# #Print Function

# print("hello world")
# print("My name is Jahanvi","i am currenty persuing B.tech")

# print("23")#string type output
# print("23+56")

# print(23)#integer type output
# print(23+56)

# #variables

# name = "Jahanvi"
# age = 19
# marks = 92.31
# print("my name is:",name)
# print("age is:",age)
# print("marks obtained are:",marks)

#to print datatype in python

# print(type(name))
# print(type(age))
# print(type(marks))

#print sum
# a=5
# b=7
# sum = a+b
# print(sum)

# #operators
# #arithematic operator

# A=78
# B=43
# print(A+B)
# print(A-B)
# print(A*B)
# print(A/B)
# print(A%B)
# print(A**B)#Means A to the power B

# #relational operator

# A=78
# B=43
# print(A==B)
# print(A!=B)
# print(A>=B)
# print(A>B)
# print(A<=B)
# print(A<B)

# #assignment operator

# num=34
# print("the num is:",num)
# num += 10
# print("the num is:",num)
# num -= 23
# print("the num is:",num)
# num *= 45
# print("the num is:",num)
# num /= 2
# print("the num is:",num)
# num %= 4
# print("the num is:",num)
# num **=2
# print("the num is:",num)

# #logical operator

# print(not True)
# print(not False)

# a=23
# b=21
# print(not(a>b))

# val1 = True
# val2 = False
# print("and operation:",val1 and val2)#both should be true
# print("or operation:",val1 or val2)#if any one is true or both true

# #type conversion

# #conversion(automatically done by the interpreter)

# a=2
# b=4.56
# sum = a+b
# print(sum)#6.56

# a="2"
# b=4.56
# print(a+b) #error will occur, python can not directly convert string into float, but it can be done maually

# #casting(done manually)

# a=1
# b="2"
# c=int(b)
# print(type(b))
# sum=a+c
# print(sum)

# d=3.14
# d=str(d)
# print(type(d))

# #input in python

# name= input("enter your name:")#string is a default datatype for input
# print("welcome",name)
# print(type(name))

# age = int(input("enter age:"))
# print(type(age),age)

# marks= float(input("enter marks:"))
# print(type(marks),marks)

#Q) WAP to input 2 numbers and print their sum

# a = int(input("enter first number:"))
# b = int(input("enter second number:"))
# print(a+b)

#Q) WAP to input side of square and find the area

# side = float(input("enter side of a square:"))
# area = side*side
# print(area)

#Q) WAP to input 2 floating point numbers and find their avg

# a = float(input("enter first number:"))
# b = float(input("enter second number:"))
# print("Average of two numbers is:",(a+b)/2)

#Q) WAP to input 2 numbers a and b, print true if a is greater than or equal to b, else print false

# a = int(input("enter first number:"))
# b = int(input("enter second number:"))
# print(a>=b)

