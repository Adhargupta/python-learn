# x=99
# def newValue():
#     x=10
#     return x
# print(x)                  # 99
# newValue()
# print(x)                  # 99

# x=99
# def newValue():
#     global x
#     x=10
# print(x)                    # 99
# newValue()
# print(x)                    # 10

# x=99
# def a():
#     x=10
#     def b():
#         print(x)
#     # b()
#     return b
# a()

#  Closure + Bag theory
# x=99
# def f1():
#     x=88
#     def f2():
#         print(x)
#     return f2
# myResult = f1()
# myResult()

x=99
def chaiCoder(num):
    def actual(x):
        return x**num
    return actual
f=chaiCoder(4)
print(f)                        # <function chaiCoder.<locals>.actual at 0x10dfed440>
# Meaning f holds the refrence of the actual function and also the rference of the x
print(f(2))
