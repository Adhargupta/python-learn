# 1. Counting Positive Numbers
# Problem: Given a list of numbers, count how many are positive.
# numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]
# 2. Sum of Even Numbers
# Problem: Calculate the sum of even numbers up to a given number n.
# 3. Multiplication Table Printer
# Problem: Print the multiplication table for a given number up to 10, but skip the fifth iteration.
# 4. Reverse a String
# Problem: Reverse a string using a loop.

# {
#     # 5. Find the First Non-Repeated Character              
#     # Problem: Given a string, find the first non-repeated character.
# }

# 6. Factorial Calculator
# Problem: Compute the factorial of a number using a while loop.

# 7. Validate Input
# Problem: Keep asking the user for input until they enter a number between 1 and 10.

# 8. Prime Number Checker
# Problem: Check if a number is prime.
# 9. List Uniqueness Checker
# Problem: Check if all elements in a list are unique. If a duplicate is found, exit the loop and print the duplicate.
# items = ["apple", "banana", "orange", "apple", "mango"]

# {
#     # 10. Exponential Backoff
        # Problem: Implement an exponential backoff strategy that doubles the wait time between retries, starting from 1 second, but stops after 5 retries.
# }


# Question 1
# numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]
# positive_numbers = []
# for i in numbers:
#     if(i>0):
#         positive_numbers.append(i)
# print(positive_numbers)

# Question 2
# n = int(input("Enter number\t"))
# temp = 0
# for i in range(n+1):
#     temp += i
# print(temp)

# Question 3
# n=int(input("Enter nunmber\t"))
# for i in range(1,11):
#     if i!=5:
#         print(n," x ",i," ",n*1)

# Question 4
# s=input("Enter string\t")
# n=len(s)
# new = ''
# for i in range(n):
#     new += s[n-i-1]
# print(new)

# Question 5
# s=input("Enter any string\t")
# for i in s:
#     n=s.count(i)
#     if(n==1):
#         print(i)
#         exit()

# Question 6
# n = int(input('Enter number\t'))
# t=1
# for i in range(1,n+1):
#     t=t*i
# print(t)

# n=int(input("Enter number\t"))
# i=1
# t=1
# while(i<n+1):
#     t=t*i
#     i+=1
# print(t)

# Question 7
# action =True
# while action==True:
#     n=int(input("Enter number\t"))
#     if(n>0 and n<10):
#         action=False
#     else:
#         print("Enter number between 1 to 10")

# Question 8
# import math
# n=int(input('Enter number\t'))
# if n <= 1:
#     print("Not Prime")
# isPrime = True
# for i in range(2,math.floor(n/2)+1):
#     if(n%i==0):
#         isPrime=False
# if(isPrime==True):
#     print("Prime")
# else:
#     print("Not Prime")

# Question 9
# items = ["apple", "banana", "orange","apple", "mango"]
# print(items)
# for i in items:
#     count = items.count(i)
#     if(count>1):
#         print(i,"listed twice")
#         exit()
# print("None item listed twice")

# unique_item = set()
# for item in items:
#     if item in unique_item:
#         print(item,"listed twice")
#         break
#     unique_item.add(item)

# Question 10
import time
duration = 1
attempts = 0
total_retries = 5

while attempts<=total_retries:
    print("Attempts",attempts, "wait untill", duration,'s')
    time.sleep(duration)
    duration *= 2
    attempts+=1
