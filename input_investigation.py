# input_investigation.py
name = input("What is your name?")

print (f"Welcome {name}")

try:
    n = int(input("Enter a number:"))
except ValueError:
    print ("not a valid number")
    n = 5

for i in range(n):
    print (i)