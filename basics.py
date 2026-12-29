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

# #strings

# #three ways to declare a string(avoids confusion)
# str1 = 'hello'
# str2 = "hello all" #--> most suitable
# str3 = """this is a string"""
# print(str1,str2,str3)

# #new line and tab
# print("my name is janvi.\n I am 19 years old")#new line
# print("what is your name?\t where are you from?")#tab space

# #basic operations on string

# #concatenation(process of combining two strings)
# str1 = "hello"
# str2 = "world"
# print(str1+str2)
# print(str1+" "+str2)#for adding space in between

# #length of string[len(str)]
# str1 = "ninety nine" #the space is also counted as an alphabet
# str2 = "sixty"   
# print(len(str1))   #11
# print(len(str2))   #5

# #indexing(starts from zero)
# str = "AI institute"
# print(str[4])#n
# print(str[3])#i
# print(str[10])#t
# print(str[7])#s

# #slicing(ending index is not printed)
# str = "Artificial Intelligence institute"
# print(str[2:6])
# print(str[3:len(str)]) #for printing till end from a particular index
# print(str[4:34])       #for printing till end from a particular index
# print(str[2:])         #for printing till end from a particular index
# print(str[:16])#printing till a particular index from starting

#negative slicing
# str = "apple"
# print(str[-3:-1]) #pl(e is at -1 so therefor it is not included)

# #string functions
# str = "artificial Intelligence institute"
# print(str.endswith("tute")) #true
# print(str.endswith("tell")) #false

# print(str.capitalize()) #does not change the actual string
# str = str.capitalize() #actual string is changed
# print(str) 

# print(str.replace("i","j"))
# print(str.replace("institute","academy"))

# print(str.find("tell")) #13
# print(str.find("out"))  #-1

# print(str.count("i"))#7
# print(str.count("ti"))#2

#Q) WAP to input users first name and print its length

# name = input("enter name:")
# print("the length of the name is:",len(name))

#Q) WAP to find occurence of $ in a string

# str = "hi, $i am the $ symbol $35.22"
# print(str.count("$"))

# #conditional statements

# #traffic light

# light = input("enter traffic light color:")

# if(light=="red"):
#     print("stop")
# elif(light=="green"):
#     print("go")
# elif(light=="yellow"):
#     print("wait")
# else:
#     print("invalid")

# #voting

# age = int(input("enter your age:"))

# if(age>=18):
#     print("eligible for voting")
# else:
#     print("not eligible")

# #grading system

# marks = float(input("enter the marks obtained:"))

# if(marks>=90):
#     print("Grade A")
# elif(marks<90 and marks>=80):
#     print("Grade B")
# elif(marks<80 and marks>=75):
#     print("Grade C")
# else:
#     print("Grade D")

# #nesting

# age = int(input("enter your age:"))

# if(age>=18):
#     if(age>=80):
#         print("cannot drive")
#     else:
#         print("can drive")
# else:
#     print("cannot drive")

#Q) WAP to check if a number entered by the user is odd or even

# num = int(input("enter a number:"))

# if(num%2==0):
#     print("the number is even")
# else:
#     print("the number is odd")

#Q) WAP to find greatest of 3 numbers entered by the user

# a = int(input("enter first number:"))
# b = int(input("enter second number:"))
# c = int(input("enter third number:"))

# if(a>=b and a>=c):
#     print(a,"is the greatest number")
# elif(b>=c):
#     print(b,"is the greatest number")
# else:
#     print(c,"is the greatest number")

#Q) WAP to check if a number is multiple of 7 or not

# num = int(input("enter a number:"))

# if(num%7==0):
#     print("the number is a multiple of 7")
# else:
#     print("not a multiple")