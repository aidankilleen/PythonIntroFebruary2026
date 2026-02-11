# building_blocks.py
# By: Aidan
# Date: 9/2/2026


# comments should add value not state the obvious
print ("Building Blocks")   # comments are ok at the end of a line

# Building Block #2 - variable
n = 10
name = "Aidan"
message = "Welcome"
f = 1.23456
b = True

# python is weakly typed, you can change the type
n = "ten"

# Building Block #3 - expressions
a = 10
b = 20

answer = a + b

# evaluate using PEMDAS
answer = (5 * a) + ((200 / b) ** 3) - (a * 27)

print (answer)

# pythonic feature - you can multiply a string
print ("*" * 50)

# Building Block #4 - functions
print ("functions") # print is a function to output something to the console
n = int("20")   # int is a function to convert something to a int


# we define a function using "def"

def greet(name):
    print ("Welcome " + name)


greet("Alice")
greet("Bob")
greet("Carol")
greet("Dan")

# nb: the indentation is not optional - it is part of the language

# we have about 70 built-in functions
# we'll be writing our own functions
# there is a standard library of functions that come with python
# there is a huge eco-system of 3rd party libraries (pypi.org)


# Building Block #6 - loop(s)
count = 1

while count <= 10:
    print (count)
    count = count + 1



# Building Block #7 - Condition (if)
n = 10

if n < 5 :
    print ("small number")
elif n < 10 :
    print ("medium number")
else:
    print ("large number")



if n < 5:
    print ("n is small")
else:
    print ("n is large")

# inline conditional statements save space
print ("n is " + "small" if n < 5 else "large")
print ("*" * 50)
n=3
print ("n is " + ("small" if n < 5 else "medium" if n < 7 else "large"))

n=6
print ("n is " + ("small" if n < 5 else "medium" if n < 7 else "large"))

n=9
print ("n is " + ("small" if n < 5 else "medium" if n < 7 else "large"))


# Building Block #8 list (array)

numbers = [2, 5, 4, 9, 8, 7, 1, 10]

print (numbers[1]) # index start at 0
print (numbers[0]) # print the first element in the list
print (len(numbers))
print ("*" * 50)

index = 0

while index < len(numbers):
    print (numbers[index])
    #index = index + 1
    index += 1
print ("*" * 50)

# more pythonic to use a for loop for iteration
for n in numbers:
    print (n)

# print (numbers[10]) index 10 is out of range - code crashes at this point

# Building block # 9 - Object

message = "hello"

print (message)
print (message.upper())

message = "this is the python course"
print (message.title())

n = 10

f = 1.234

# we can create our own objects
# we will mostly be using objects that were written by someone else
# coming (standard library, 3rd party libraries)


# some common errors
# not saving the file
# open a folder not a file
# in python you can reassign anything including built-in functions
# be careful naming files - there is already a file called "random.py" in the standard library

#print = "hello"

# there is a built-in function called "list()"
#list = [12, 3, 2, 5, 9]


#  print (print)





















print ("finished")
















































