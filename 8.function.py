# 1. Basic Function Syntax
# Problem: Write a function to calculate and return the square of a number.

# 2. Function with Multiple Parameters
# Problem: Create a function that takes two numbers as parameters and returns their sum.

# 3. Polymorphism in Functions
# Problem: Write a function multiply that multiplies two numbers, but can also accept and multiply strings.

#***  4. Function Returning Multiple Values
# Problem: Create a function that returns both the area and circumference of a circle given its radius.

# 5. Default Parameter Value
# Problem: Write a function that greets a user. If no name is provided, it should greet with a default name.

# {
    # 6. Lambda Function
    # Problem: Create a lambda function to compute the cube of a number.
# }

# {
    # 7. Function with *args
    # Problem: Write a function that takes variable number of arguments and returns their sum.
# }

# {
    # 8. Function with **kwargs
    # Problem: Create a function that accepts any number of keyword arguments and prints them in the format key: value.
# }


# {
     # 9. Generator Function with yield
     # Problem: Write a generator function that yields even numbers up to a specified limit.
# }

# 10. Recursive Function
# Problem: Create a recursive function to calculate the factorial of a number.

# ************************************************************************************************************ #

# 1. Basic Function Syntax
# def square(a):
#     # print(a**2)
#     return  a**2
# print(square(5))

# 2. Function with Multiple Parameters
# def sum(a,b):
#     return a+b
# print(sum(1,2))

# 3. Polymorphism in Functions
# def mul(a,b):
#     return a*b
# print(mul("1",2))                   # write one twice 11

# 4. Function Returning Multiple Values
# import math
# def circle(r):
#     # area = (math.pi).__round__(4)*r*r
#     area = round(math.pi,4)*r*r

#     circumfarance= 2*round(math.pi)*r
#     return area,circumfarance

# # print(circle(4))                # gives value in touple

# a,b = circle(4)
# print(a,"\n",b)

# 5. Default Parameter Value
# def greetUser(s="Hello there"):
#     return s
# print(greetUser())
# print(greetUser("Adhar"))

# 6. Lambda Function.               ----->              For one line statement that won't be used again
# cube = lambda x: x**3
# print(cube(3))

# 7. Function with *args
# def summation(*args):
#     print(args)                                             # This gives us touple
#     print(*args)                                            # This givees us value

# print(summation(1,2))
# # print(summation(1,2,3))
# # print(summation(1,2,3,4,5))s

# 8. Function with **kwargs
# def print_key_value(**kwargs):
#     for key,value in kwargs.items():
#         print(f'{key}:{value}')

# print_key_value(name="Adhar")
# print('\n')
# print_key_value(name="Adhar", classs = "BCA")
# print('\n')
# print_key_value(name="Adhar", classs = "BCA", age = 21)

# 9. Generator Function with yield
# def even_generator(limit):
#     for i in range(2,limit+1,2):
#         # print(i)
#         # return i                                # We want here that it returns 2 then 4 ... etc like it remembers the orevious value that it returned 2 now return me 4 then 6 ...
#         yield i
    
# # even_generator(23)
# # print(even_generator(23))
# for num in even_generator(10):
#     print(num)

def factorial(num):
    if num==0:
        return 1
    else:
        return num*factorial(num-1)
print(factorial(5))