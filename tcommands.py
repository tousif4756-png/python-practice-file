#Create a list from 1 to 20 and count even numbers

# numbers = list(range(1, 21))

# count = 0
# for num in numbers:
#     if num % 2 == 0:
#         count += 1

# print(numbers)
# print("Even numbers count:", count)

# #find the smallest number in the list

# numbers = [10, 5, 8, 2, 15, 3]

# smallest = min(numbers)

# print("Smallest number:", smallest)

# #method 2

# numbers = [10, 5, 8, 2, 15, 3]

# smallest = numbers[0]

# for num in numbers:
#     if num < smallest:
#         smallest = num

# print("Smallest number:", smallest)


# #Take a number and divisor at the input and check if it is divisible by divisor

# number = int(input("Enter a number: "))
# divisor = int(input("Enter divisor: "))

# if number % divisor == 0:
#     print("The number is divisible by divisor")
# else:
#     print("The number is not divisible by divisor")
    
# #reverse a list of numbers 1 to 20

# numbers = list(range(1, 18))

# numbers.reverse()

# print(numbers)

# #take a number at input and check it is prime

# number = int(input("Enter a number: "))

# count = 0

# for i in range(1, number + 1):
#     if number % i == 0:
#         count += 1

# if count == 2:
#     print("Prime number")
# else:
#     print("Not a prime number")
    
#Write a programme to find positive numbers in a list of integers

# int = [100, -5, 32, -100, 750, 0, -2, 81]

# lits = [100, -5, 32, -100, 750, 0, -2, 81]

# count = 0
# for num in lits:
#     if num > 10:
#         count += 1
# print("count:",count)

#create a list of 10 element and find the average of its element

# numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# total = 0

# for num in numbers:
#     total = total + num

# average = total / len(numbers)

# print("Average:", average)


#even and odd


# numbers = [10, 15, 22, 31, 40, 47, 52, 63, 70, 81]

# even = []
# odd = []

# for num in numbers:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)

# print("Even numbers:", even)
# print("Odd numbers:", odd)


#count number divisible by 5 in the list
#list = [10, 25, 36, 58, 45, 100, 35,95]

# list = [10, 25, 36, 58, 45, 100, 35, 95]

# count = 0

# for num in list:
#     if num % 5 == 0:
#         count += 1

# print("Numbers divisible by 5:", count)

# numbers = [10, 25, 36, 58, 45, 100, 35, 95]

# divisible = [num for num in numbers if num % 5 == 0]

# print("Numbers divisible by 5:", divisible)
# print("Count:", len(divisible))


#create a list of 10 elements and seprate it as even number and create a new list with those even numbers

# numbers = [10, 25, 36, 58, 45, 100, 35, 95, 42, 17]

# even_numbers = []

# for num in numbers:
#     if num % 2 == 0:
#         even_numbers.append(num)

# print("Original list:", numbers)
# print("Even numbers:", even_numbers)

#list [10, 27 33 72 48 74 94 36 54 75]
#replace the value 72 by 75 in the sme file

# shaiksha = [10, 27, 33, 72, 48, 74, 94, 36, 54, 75]

# shaiksha[shaiksha.index(72)] = 75

# print(shaiksha)


#input = [1 0 5 0 8  3 0]
#create a new list that contain only the non zero element

# input = [1, 0, 5, 0, 8, 3, 0]

# new_list = []

# for i in input:
#     if i != 0:
#         new_list.append(i)

# print(new_list)

# input = [-2 5 -7 8 3 0 -1 0]

numbers = [-2, 5, -7, 8, 3, 0, -1, 0]


even_numbers = []
odd_numbers = []


for num in numbers:
    
    if num % 2 == 0:
        
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Original list:", numbers)
print("Even numbers:", even_numbers)
print("odd numbers:", odd_numbers)


#input = [18 5 20 8]
#sort the list in ascending order

input = [18, 5, 20, 8]

new_list = sorted(input)

print(new_list)

#litst

list1 = [1, 2, 3, 3, 5]
list2 = [1, 2, 4, 3, 5]
list3 = [2, 2, 4, 5]
result = list(set(list1) & set(list2) & set(list3))
print(result)

#using if and else categories student marks

# <50  = average
# shows = 58 to 78
# above 75.

