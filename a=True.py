# a=True
# b=False
# c=True
# d=False
# print(a+b)
# print(a-b)
# print(a+c)
# print(d+
# b)


# 
# flower=["rose","lily","lotus"]
# print("lotus"in flower)
# print("jasmine"not in flower)


# a="rose"
# print(a is "rose")
# b="fig"
# print(b is not "rose")
# print(a is "fig")


# x=[5,6,7]
# y=[5,6,7]
# z=x
# print(x is y)
# print(x is not y)
# print(x is z)

# r=int(input("enter the radius="))
# print("area of the circle :",3.14*r*r)

# a=int(input("enter num1:"))
# b=int(input("enter num2:"))
# a,b=b,a
# print("num1:",a)
# print("num2:",b)

# num1=int(input("enter num1:"))
# num2 = int(input("enter num2:"))
# print("remainder:",num1%num2 )
#----------conditional statement-------

# # if else
# age=int(input("enter your age:"))
# if age>=18 and age<30:
#     print("you are an adult ")
# elif age<18 and age>=13:
#     print("you are a teenager")
# elif age<13:
#     print("you are a child")
# elif age>=30 and age<60:
#     print("you are in middle age")
# else:
    # 
#-----------random numbers----------
import random

r=random.randint(5,25)
num=int(input("enter a number:"))
if num<r:
    print("guessed number is lower than random number")
elif num>r:
    print("guessed number is greater than random number")
else:
    print("you guessed the right number")
print("random number is:",r)
#-----------seed in random------
import random
random.seed(55)
r=random.randint(15,80)
num=int(input("enter a number:"))
if num<r:
    print("number guessed is low")
elif num>r:
    print("number guessed is high")
else:
    print("you guessed right")
print("random number is:",r)
 



