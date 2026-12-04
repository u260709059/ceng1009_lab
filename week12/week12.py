# list1 = [1,2,3,4]
# list2 = ["Red","Green","Black"]
# def combine(list1, list2):
#     list3 = list1 + list2
#     return list3
# print(combine(list1, list2))
#
# list_a = [1,2,3,4,5]
# list_b = [3,4,5,6,7]
#
# def is_in_other_list(list1, list2):
#     list3 = []
#     for item in list1:
#         if item in list2:
#             list3.append(item)
#     return list3
# print(is_in_other_list(list_a, list_b))
#
# def palindrome_list(list):
#     x = ""
#     new_list = list[::-1]
#     if new_list == list:
#         x = "Palindrome"
#         return x
#     else:
#         x = "Not Palindrome"
#         return x
#
# list = [1, 2, 3, 2, 1]
# print(palindrome_list(list))
#
# def second_largest(list):
#     max_num = max(list)
#     second = None
#     for num in list:
#         if num != max_num:
#             if second == None or num > second:
#                 second = num
#     return second
# print(second_largest([1,2,3,4,5,8,6,7,9]))
#
# def filter_range(list):
#     new_list = []
#     for i in range(len(list)):
#         if list[i] >= 10 and list[i] <= 50:
#             new_list.append(list[i])
#     return new_list
# list1 = [4,5,15,6,87,29]
# print(filter_range(list1))
#
# def interleaveStrings(str1, str2):
#     result = ""
#     for i in range (len(str1)):
#         result += str1[i] + str2[i]
#     return result
# print(interleaveStrings("cat", "dog"))
#
# def factorial(n):
#     factorial = 1
#     for i in range(1, n+1):
#         factorial *= i
#     return factorial
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
# print(isStrong(145))
#
# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("Passed: " + str(passed))
# print("Failed: " + str(failed))
# if count == 0:
#     print("No score entered")
# else:
#     print("Average: ",total/count)