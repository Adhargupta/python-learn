# Problem 1: Timing Function Execution
# Problem: Write a decorator that measures the time a function takes to execute.

# Problem 2: Debugging Function Calls
# Problem: Create a decorator to print the function name and the values of its arguments every time the function is called.

# Problem 3: Cache Return Values
# Problem: Implement a decorator that caches the return values of a function, so that when it's called with the same arguments, the cached value is returned instead of re-executing the function.

# Question 1
# import time
# def timer(func):                                        # we are passing entire function like sum or any other with logic and it's variable
#     def wrapper(*args,**kwargs):                        # here, *args ---> multiple arguments passes    **kwargs ----> key value pairs passes
#         # Record the time before execution of the function
#         start = time.time()

#         result = func(*args,**kwargs)                   # So think like any exection of the function happen here like if pass sum then summation happens here

#         # Record the time after execution of the function
#         end = time.time()
#         print(f"{func.__name__} ran in {end-start} time")           # So func.__name__ is used to give the name of the function that is passed in timer
#         return result                                   # so the value of wrapper is result
#     return wrapper                                      # so timer function gives the wrapper 

# @timer                                     # this is decorator --> which means after execution of timer this function should run
# def example_func(n):
#     time.sleep(n)
# example_func(2)

# Question 2
# def function(func):
#     def wrapper(*args,**kwargs):
#         args_value = ', '.join(str(arg) for arg in args )
#         kwargs_value = ', '.join(f'{key} is key and {value} is value' for key,value in kwargs.items())
#         print(f"{func.__name__} is the name of the function and {args_value} and {kwargs_value} are the arguments")
#         return func(*args,**kwargs)
#     return wrapper
# @function
# def run(n):
#     return n
# run(4)

# Question 3
import time


def cache(func):
    cache_value = {}
    print(cache_value)
    def wrapper(*args):
        if args in cache_value:
            return cache_value[args]
        result = func(*args)
        cache_value[args] = result
        return result
    return wrapper

@cache
def long_running_function(a,b):
    time.sleep(4)
    return a+b

print(long_running_function(2,3))
print(long_running_function(2,3))