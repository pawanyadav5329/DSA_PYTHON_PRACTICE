# User will input (3ages).Find the oldest one
#
# a=input("a :")
# b=input("b :")
# c=input("c :")
# if a>b and a>c:
#     print(a)
# elif b>a and b>c:
#     print(b)
# else:
#     print(c)

# Write a program that will convert celsius value to fahrenheit

# c=int(input(" celcius : "))
# f = (c * 1.8) + 32
# print(f)

# User will input (2numbers).Write a program to swap the numbers
# a=input("num1 : ")
# b=input("num2 : ")
# print(b,a)

# Write a program that will reverse a four digit number.Also it checks whether the reverse is true.
# a =(input("enter num : "))
# print(a.swapcase)
# if len(a)==4:
#     l=[]
#     for i in a:
#         l.append(a)
#     print(l)
# else:
#     print("invalid input")

# Write a program that will tell whether the number entered by the user is odd or even.
# a=int(input("Enter number : "))
# if a%2==0:
#     print(f'{a} is Even. ')
# else:
#     print(f'{a} is odd. ')

# Write a program that will tell whether the given year is a leap year or not.
# year=int(input("Enter year : "))
# if year%4 == 0 and year%100!= 0 or year%400 == 0:
#     print(f"{year} is leap year. ")
# else:
#     print("Not a leap year. ")

# Write a program to find the euclidean distance between two coordinates.
import math
# x1=int(input("x1: "))
# y1=int(input("y1: "))
# x2=int(input("x2: "))
# y2=int(input("y2: "))
# z=math.sqrt((x2-x1)**2 + (y2-y1)**2)
# print(round(z,3))

# Write a program that take a user inputr of three angles and will find out whether it can form a triangle or not
#
# a=int(input("a: "))
# b=int(input("b: "))
# c=int(input("c: "))
# z=180
# if a+b+c==z and a>0 and b>0 and c>0:
#     print("it can form a triangle.")
# else:
#     print("it can't form a triangle.")

# Write a program that will take user input of cost price and selling price and determines whether its a loss or a profit

# cost_price = int(input("Enter cost price : "))
# selling_price = int(input("Enter selling price : "))
# if selling_price>cost_price:
#     cp=((selling_price-cost_price)/cost_price)*100
#     CP=round(cp,2)
#     print(f"Profit of {CP}%")
# else:
#     sp=((cost_price-selling_price)/cost_price)*100
#     SP=round(sp,2)
#     print(f"Loss of {SP}%")


# Write a program to find the volume of the cylinder. Also find the cost when ,when the cost of 1litre milk is 40Rs.
# r = int(input("Enter the radius of cylender : "))
# h = int(input("Enter the height of cylender : "))
# vol = 3.14*r*r*h
# print("volume of cylender is : ",round(vol,2))
# l = int(input("Enter the milk(in liter) : "))
# print(f"price of {l} liter milk is 🥛: ",l*40)

# Given a string s representing time in 24-hour format "HH:MM", compute the smallest angle in degrees between the hour and minute hands of an analog clock.

# l=[x for x in range(30)]
# import sys
# print((sys.getsizeof(l)))
# x=iter(l)
# for i in x:
#     print(i**3)
# print(sys.getsizeof(x))
#
#

def recurFunc(n):
    if n>1:
        recurFunc(n-1)
    print(n)

recurFunc(20)










