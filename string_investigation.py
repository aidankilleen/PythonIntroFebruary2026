# string_investigation.py

name = "aidan"

# we have access to the string functions via the . operator
print (name.capitalize())

# we can concatenate (join) two strings together
message = "Welcome " + name

print (message)

n = 100

# you can't concatenate a string with a number
# print ("The answer is " + n)
print ("The answer is " + str(n))

a = 10
b = 20
answer = a + b

print (str(a) + " + " + str(b) + " = " + str(answer))

# there is a better way - use f-strings
print (f"{a} + {b} = {answer}")

# you can put an expression into an f-string
print (f"{a} + {b} = {a+b}")

n = 3
print (f"The value {n} is {"large" if n > 5 else "small"}")

# you can multiply a string
values = [35, 13, 29, 10, 8, 3]

for v in values:
    print (f"{v}\t", "*" * v)


# multiline strings

message = """
10
20
===
30
"""

print (message)

message = f"""
{a}
{b}
====
{a+b}
"""

print (message)

# escape sequences introduced by \
print ("line1\nline2")
print ("column 1\tcolumn 2")
print ("press the \"red\" button")

# you can use " and ' interchangably

message = 'this is a string'
message = "this is a string"

lastname = "O'Sullivan"
message = 'Press the "red" button'
print (message)

# you need to escape the \ character - very common for files
filename = "c:\\my documents\\somefile.txt"

print (filename)

