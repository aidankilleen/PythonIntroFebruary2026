# slice_investigation.py

numbers = [1,2,3,4,5,6,7,8,9,10]
text = "abcdefghijklmnopqrstuvwxyz"

print (numbers[0])
print (text[0])

# pythonic - you can use a negative index -1 is the last item
print (numbers[-1])
print (text[-1])

print (numbers[-4])
print (text[-4])

# pythonic - putting more than 1 item into the square brackets
# [start:stop]  start is inclusive, stop is exclusive
print (numbers[1:4])
print (text[1:4])


print (numbers[:4]) # leave out start - it is 0
print (text[:4])

print (numbers[4:]) # leave out stop - it goes to the end
print (text[10:])

# [start:stop:step]

print (numbers[2:6:2])
print (text[::2])

print (text[::2])
print (text[1::2])

# step of -1 reverses the list(s)
print (text[::-1])
print (numbers[::-1])

# copying a list
print (numbers)

copied_numbers = numbers    # NB: this does not copy the list
copied_numbers[0] = 999
print (numbers)
print (copied_numbers)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

copied_numbers = numbers[:] # slice with no start and no stop, copies the list

copied_numbers[0] = 999

print (numbers)
print (copied_numbers)









