#Basics of list in python

# marks = [76.4,45.6,98.7,67.4,89.6]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(marks[1])
# print(len(marks))

# student = ["akshat", 23, 76.4, "male"]
# print(student[0])
# student[0] = "naman"   #list is mutable
# print(student)

# #list slicing
# marks = [76.4,45.6,98.7,67.4,89.6]
# print(marks[1:4])  # prints elements from index 1 to 3
# print(marks[:3])   # prints elements from index 0 to 2
# print(marks[2:])   # prints elements from index 2 to end

# #negative slicing
# print(marks[-4:-1])  # prints elements from index -4 to -2

# #list methods

# num = [34, 56, 78, 90, 12]
# num.append(45)  # adds 45 at the end of the list
# print(num)

# num.insert(2, 67)  # inserts 67 at index 2
# print(num)

# num.sort()  # sorts the list in ascending order
# print(num)

# num.sort(reverse=True)  # sorts the list in descending order
# print(num)

# num.reverse()  # reverses the list
# print(num)

# num.remove(78)  # removes the first occurrence of 78
# print(num)

# num.pop()  # removes the last element
# print(num)  

# list1 = ["apple", "banana", "cherry"]
# list1.sort()  # sorts the list in ascending order
# print(list1)

# list1.sort(reverse=True)  # sorts the list in descending order
# print(list1)

#basics of tuple in python

# tuple1 = (34, 56, 78, 90, 12)
# print(tuple1)
# print(type(tuple1))
# print(tuple1[0])
# print(tuple1[2])

# tup[0] = 45  # This will raise an error because tuples are immutable

# tup = () #empty tuple
# print(tup)
# print(type(tup))

# tup=(1,) #tuple with single element
# print(tup)
# print(type(tup))

# #tuple slicing
# tuple1=(34, 56, 78, 90, 12)
# print(tuple1[1:4])  # prints elements from index 1 to 3
# print(tuple1[:3])   # prints elements from index 0 to 2
# print(tuple1[2:5])  # prints elements from index 2 to 4

# #tuple methods
# tup = (34, 56, 78, 90,56, 12)
# print(tup.count(56))  # prints the number of occurrences of 56
# print(tup.index(78))  # prints the index of the first occurrence of 78

# #Q) WAP to asl the user to enter names of their 3 favorite movies and store them in a list

# a = input("Enter the name of your first favorite movie: ")
# b = input("Enter the name of your second favorite movie: ")
# c = input("Enter the name of your third favorite movie: ")
# movies = [a, b, c]
# print(movies)

# #Q) WAP to check if a list contains palindrome of elements

# list1 = [23,45,55,55,45,23]
# list2 = list1.copy()
# list2.reverse()

# if list1 == list2:
#     print("The list is a palindrome.")
# else:
#     print("The list is not a palindrome.")

# #Q) WAP to count number of students with the "A"grade in the tuple

# grades = ("A", "B", "A", "C", "A", "D")
# grade_count = grades.count("A")
# print("Number of students with grade A:", grade_count)

# #store values in a list and sort from "A" to "D"
# grades_list = ["A", "B", "A", "C", "A", "D"]
# grades_list.sort()
# print("Sorted grades:", grades_list)

