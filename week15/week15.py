# def divide(a,b):
#     try:
#         print("Program is starting")
#         result = a/b
#         print(result)
#     except ZeroDivisionError:
#         print("Division by zero is impossible")
#     print("Program is finished")
# divide(10,4)
# divide(5,0)
#
# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print("Invalid input")
#         except ValueError:
#             print("Invalid input")
# readposint()
#
# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Hatalı ifade"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result = a + b
#         elif op == "-":
#             result = a - b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#             result = a / b
#         else:
#             return "Bilinmeyen işlem"
#     except ValueError:
#         return "Sayı değil"
#     except ZeroDivisionError:
#         return "Sıfıra bölünemez"
#     return result
#
# while True:
#     text = input("İşlem (çımak için q): ")
#     if text == "q":
#         break
#     print(calculate(text))
#
# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Geçersiz indeks")
#     except ZeroDivisionError:
#         print("Sıfıra bölme")
#     else:
#         print("Sonuç:", result)
#     finally:
#         print("İşlem tamam")
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)
#
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
# def total_cost(prices, cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity = int(cart[item])
#             total = total + quantity * prices[item]
#         except ValueError:
#             print("Invalid cart item")
#         except KeyError:
#             print("The key is not found")
#     return total
#
# print("Total is: ",total_cost(prices, cart))