# string_formatting_investigation.py

n = 10
n = 0b10
print (n)
n = 0b10101010
print (n)

h = 0xff
print (h)

o = 0o77
print (o)

n = int("10")
print (n)
n = int("10", 2)
print (n)
n = int("10", 16)
print (n)

print (f"{n:0b}")
print (f"{n:0x}")
print (f"{n:0o}")

n = 255
print (f"{n:08b}")
n = 1
print (f"{n:08b}")

# binary operators >> is shift right
n = 255
while n > 0:
    print (f"{n:08b}")
    n >>= 1

name = "Aidan"

print (f"Welcome {name:>15} to Cork")
print (f"Welcome {name:15} to Cork")

n = 1.23456

print (f"The price is {n:10.3} dollars")
