
# Google Cloud AI Hackathon
# Week 1 - Python Practice

# Program 1: Check whether a number is even or odd
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Program 2: Check positive, negative or zero
num = int(input("\nEnter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# Program 3: Find the largest of three numbers
a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Program 4: Print multiplication table
num = int(input("\nEnter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# Program 5: Calculate sum of numbers from 1 to 10
total = 0

for i in range(1, 11):
    total += i

print("\nSum =", total)
