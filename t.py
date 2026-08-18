#mini programme calculator

# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))

# operator = input("Enter operator (+, -, *, /): ")

# if operator == "+":
#     print("Result:", num1 + num2)

# elif operator == "-":
#     print("Result:", num1 - num2)

# elif operator == "*":
#     print("Result:", num1 * num2)

# elif operator == "/":
#     if num2 != 0:
#         print("Result:", num1 / num2)
#     else:
#         print("Cannot divide by zero")

# else:
#     print("Invalid operator")


##project Time

#create a list of five elements and print it


my_list = [10, 20, 30, 40, 50]

print(my_list)

#reverse the same list
my_list = [10, 20, 30, 40, 50]
my_list.reverse()

print(my_list)

#find common elements between two lines

set1 = {10, 20, 30, 40,60}
set2 = {50, 80, 30, 20, 10}

common = set1 & set2
print(common)

#create a dictionory of studenrt and update marks
student = {
    "name": "Rahul",
    "age": 20,
    "marks": {
        "Math": 85,
        "Science": 90,
        "English": 80
    }
}

print(student)
print(student["marks"])

#update subject marks

student = {
    "name": "Rahul",
    "age": 20,
    "marks": {
        "Math": 85,
        "Science": 90,
        "English": 80,
        "Hindi": 100
    }
}

student["marks"]["English"] = 95

print(student)


