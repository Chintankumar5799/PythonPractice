# try:
#     a=int(input("Enter a number:"))
#     result=10/0
# except ZeroDivisionError as e:
#     print("Zero division error ",e)
# except ValueError as e:
#     print("ValueError error ",e)



try:
    a=int(input("Enter a number:"))
    result=10
except ZeroDivisionError as e:
    print("Zero division error ",e)
else:
    print("No Error")
finally:
    print("Finally")


# def set_age(age):
#     if age<0:
#         raise ValueError("age cannot be negative")
#     print("Age set to ",age)
#
# try:
#     set_age(-5)
# except ValueError as e:
#     print("ValueError error ",e)
