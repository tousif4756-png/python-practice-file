#Data structures
# shopping = ['milk','egg','fruits']
# print(shopping)

# fruits = ['Apple','mango','banana','orange']
# print(fruits[2])
# print(fruits[3])

# name = ['rahul','suhail','karthik','roshamn','innu','bittu']
# print(name[0])
# print(name[2])
# print(name[5])

# fruits = ['apple','banana','orange','papaya','pomegranatre']

# print(fruits[-1]) 
# print(fruits[-3]) 

# #list slicing
# numbers = ['20','45','13','73','89']
# print(numbers[1:4])

#append{}, insert{}, remove{}

# names  = ["asha","aahil","kiran","innu"]

# names.append("karthik")
# names.insert(3, "suhail")
# names.remove("asha")

# print(names)

#pop0{} sort{} reversed{}


# num = [1, 10, 18]
# num.sort()
# num.reverse()
# last = num.pop()
# print(num)
# print(last)

# #Tuples packing and unpacking


#assesment
# #add t6wo numbers
# a, b = (7, 3)
# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)

# #create alist and insert a value

# my_list = [15, 25, 36]

# my_list.insert(1, 15)

# print(my_list)

#programme if else staement

# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

# names = {"karthik","bts","into","sanjay","gandhi","suhail"}
# print(names)

# numbers = {10,20,320,50,60}
# print(numbers)

# empty = set()

# student = {
#     "name": "asha",
#     "age": 22,
#     "marks": 25

# }

# print(student["name"])
# print(student["age"])
# print(student["marks"])


#adding and updating dictnary values
# student = {"name": "asha", "marks": 80}

# student["marks"] = 90
# student["city"] = "Bengakuru"

# print(student)

#DSA

#stack, linked list , queue,  tres, graphs

#stacks

stack = []

stack.append(20)
stack.append(10)
stack.append(30)

print(stack)

item = stack.pop()
print(item)
print(stack)

#Queue

Queue = []

Queue.append("aisha")
Queue.append("shasha")
Queue.append("suhail")

person = Queue.pop(0)

print(person)
print(Queue)

#writ a programme to find leap year

#include <stdio.h>
year = int(input("Enter a year: "))

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a Leap Year")
else:
    print(year, "is not a Leap Year")
    
    
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Result:", num1 + num2)

elif operator == "-":
    print("Result:", num1 - num2)

elif operator == "*":
    print("Result:", num1 * num2)

elif operator == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid operator")

#writ a programme to swap two values without using temp variable

a = int(input("Enter first value: "))
b = int(input("Enter second value: "))

print("Before swapping:")
print("a =", a)
print("b =", b)

a, b = b, a

print("After swapping:")
print("a =", a)
print("b =", b)


# write a built in function to findsecond largest number in list without using built in or function or sorted
numbers = [10, 25, 7, 40, 15, 30]

largest = numbers[0]
second_largest = numbers[0]

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num

print("Largest number:", largest)
print("Second largest number:", second_largest)