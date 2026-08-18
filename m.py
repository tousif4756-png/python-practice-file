# # # Algorithm 
# # numbers = [18, 25, 7, 48, 18]

# # largest = numbers[0]

# # for n  in numbers:
# #     if n > largest:
# #         largest = n
        
# # print(largest)

# # numbers = [18, 25, 7, 48, 18]

# # smallest = numbers[0]

# # for n  in numbers:
# #     if n < smallest:
# #         smallest = n
        
# # print(smallest)

# # numbers = [18, 25, 7, 48, 18]

# # largest = numbers[0]

# # for n  in numbers:
# #     if n == largest:
# #         largest = n
        
# # print(largest)



# #linear search break statement

# # numbers = [1, 25, 40, 18]

# # target = 25

# # for i in range(len(numbers)):
# #     if numbers[i] == target:
# #         print("found at index", i)
# #         break
# #     else:
# #         print("not found")


# # number = [10, 20, 30, 40, 50, 60, 70]
# # largest = number[0]
# # Target = 60
# # Middle = 30
# # for i in range(len(number)):
# #     if number[i] > Middle:
# #         if number[i] ==Target:
# #             print("number found at index",i)
# # else:
# #     print("number not found")


# # [10, 20, 30, 40, 50, 60, 70]

# # target = 60

# # Middle = 40

# # 60 > 40

# # middle = 60


# # arr = [10, 20, 30, 40, 50, 60, 70]

# # target = 60

# # middle = arr[3]

# # print(middle)

# # if target > middle:
# #     middle = arr[5]

# # print(middle)


# #bubble sort python

# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n):
#         for j in range(0, n-i-1):
#             if arr[j] > arr[j+1]:
#                 arr[j], arr[j+1] = arr[j+1], arr[j]
                
                
# numbers = [5, 3, 4, 1]
# bubble_sort(numbers)
# print(numbers)


# def selection_sort(arr):
#     for i in range(len(arr)):
#         min_index = 1
#         for j in range(i+1, len(arr)):
#             if arr[j] < arr[min_index]:
#                 min_index = j
#         arr[i], arr[min_index] = arr[min_index], arr[i]
                
                
# numbers = [5, 3, 4, 1]
# selection_sort(numbers)
# print(numbers)



# #insert sort
# def insertion_sort(arr):
#     for i in range(1, len(arr)):
#         key = arr[i]
#         j = i - 1
#         while j >= 0 and arr[j] > key:
#             arr[j+1] = arr[j]
#             j -= 1
#         arr[j+1] = key
        
# numbers = [5, 3, 4, 1]
# insertion_sort(numbers)
# print(numbers)



#Class room practice

#write an algorithm to find the smallest number in the list

# numbers = [18, 25, 7, 48, 18]

# smallest = numbers[0]

# for n  in numbers:
    
#     if n < smallest:
        
    
#         smallest = n
        
# print(smallest)

# #implement linear search for a target

# numbers = [25, 10, 33, 40, 73,]

# target = 25

# for i in range(len(numbers)):
    
#     if numbers[i] == target:
        
#         print("found at index", i)\
            
#         break
        
#     else:
        
#         print("not found")
        
        
# #Explain why binary search needs sorted data


# #Bubble sort plot on [5 4 3 2]

# def bubble_sort(arr):
    
#     n = len(arr)
    
#     for i in range(n):
        
#         for j in range(0, n-i-1):
            
#             if arr[j] > arr[j+1]:
                
#                 arr[j], arr[j+1] = arr[j+1], arr[j]
                
                
# numbers = [5, 4, 3, 2]
# bubble_sort(numbers)
# print(numbers)


# #selection sort using the [5 4 3 2]

# def selection_sort(arr):
#     for i in range(len(arr)):
#         min_index = 1
#         for j in range(i+1, len(arr)):
#             if arr[j] < arr[min_index]:
#                 min_index = j
#                 arr[i], arr[min_index] = arr[min_index], arr[i]
# numbers = [5, 3, 4, 1]
# selection_sort(numbers)
# print(numbers)

# #