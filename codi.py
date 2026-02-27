# Program to find sum of whole numbers up to n

n = int(input("Enter a number: "))

total = 0

for i in range(n + 1):
    total += i

print("Sum of whole numbers is:", total)