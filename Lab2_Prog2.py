# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, nor tolerate those who do"
# "I have not given or received any unauthorized aid on this assignment"
#
# Name: Param Patel
# Section: 537
# Assignment: Team Lab 2.2
# Date: 09 September 2025

# part a
num = 1
x = 1
power = 0
funcion = (1 + (1 / x))**x
while x <= 10000000:
    funcion = (1 + (1 / x)) ** x
    print("function = ", funcion)
    power = power + 1
    x = num * (10**power)