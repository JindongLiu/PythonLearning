import sys
from itertools import product

# print('hello world')
# print("one", "two", "three")
# print("one", "two", sep="-")
# print("Hello", end="!")

# print("Hello", end=" ")
# print("world")

# name = input("what is your name?")
# print("Hello",name)

# converting datatype
# age = int(input("please input your age:"))
# height = float(input("please input your height:"))
# print("your age is:", age, ". your height is", height,"cm")

# comments 注释

# print("""
# first line,
# second line,
# third line
# """)

# item = 10
# total = (item * 2 +
#          item * 3 +
#          item * 4
#          )
# print(total)
#
# total2 = 20 * 2 +\
#          20 * 3 +\
#          20 * 4
# print(total2)

# print('i \' m liujindong ')
# print("i \" m liu\\jindong ")

# Exercise1: average three test score
# score1 = float(input("please input your score1:"))
# score2 = float(input("please input your score2:"))
# score3 = float(input("please input your score3:"))
#
# average = (score1 + score2 + score3) / 3
#
# print("Your average score is", average)

# Exercise2 。 Sum and product
# Define  variables
# num1 = float(input("please enter the num1:"))
# num2 = float(input("please enter the num2:"))
# # num3 = int(input("please enter the num3:"))
#
# # Calculate sum and product
# sum = num1 + num2
# product = num1 * num2
#
# # Print
# print(f"The two numbers sum is:{sum}")
# print(f"The product is:{product} ")
# print(f"{sum: .2f}")

# BMI Calculator BMI = weight(kg)/height(m)2

# input and data type converstion: String to float
weight = float(input("please enter my weight(kg): "))
height = float(input("please enter my height(m): "))

bmi = weight / (height ** 2)

print(f"My BMI is: {bmi:.2f}")
