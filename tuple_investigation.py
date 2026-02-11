# tuple_investigation.py

t = (5, 3, 1, 2, 8, 10, 7)

print (t[0])
print (t[-1])
print(len(t))
print(t[2:5])
print (t[::-1]) # reverse the tuple

# a tuple is an immutable list
# ie a list you can't change
# t[0] = 999

# return multiple answers from a function
def process_list(numbers):

    mx = max(numbers)
    mn = min(numbers)
    return (mn, mx)

numbers = [27, 18, 1, 3, 6, 99, 87, 65, 34]

answer = process_list(numbers)

print (f"The answer is {answer}")
print (f"min:{answer[0]}")
print (f"max:{answer[1]}")

# assign multiple variables using a tuple
(a, b, c) = (1, 2, 3)
print (a, b, c)
(mn, mx) = process_list([4,3,5,6,7,10,1])
print (f"{mn} {mx}")

# note: the round brackets aren't always needed
mn, mx = process_list([6,5,4,310,9,3])
print (f"{mn} {mx}")

a, b, c = 3, 2, 1
print (a, b, c)

# use a tuple to swap variables

a = 99
b = 66

print (f"a={a}  b={b}")
# traitionally you needed a temporary variable to 
# store one of the values during the swap
t = a
a = b
b = t

print (f"a={a}  b={b}")

# use a tuple instead
(a, b) = (b, a)

print (f"a={a}  b={b}")

a, b = b, a     # round brackets not needed

print (f"a={a}  b={b}")

# if you ever need a single item tuple
t = (1,)












