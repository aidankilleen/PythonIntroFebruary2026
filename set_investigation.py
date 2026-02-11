# set_investigation.py

# a set is a list with no repeating values
numbers = {1, 2, 1, 2, 3, 4, 3, 4, 5}
print (numbers)

names = {"Alice", "Bob", "Alice", "Carol", "Bob"}
print (names)

for name in names:
    print (name)

print (len(names))

# print (names[0])

# explore set operations
colours1 = {"red", "green", "blue", "orange", "purple"}
colours2 = {"orange", "white", "red", "violet", "pink"}

common_colours = colours1.intersection(colours2)
print (common_colours)

combined_colours = colours1.union(colours2)
print (combined_colours)

colours1_only = colours1.difference(colours2)
print(colours1_only)

colours2_only = colours2.difference(colours1)
print(colours2_only)

print ("*" * 50)
# union is | not +
print (colours1 | colours2)

# intersection is &
print (colours1 & colours2)

# symmetric difference is ^ - elements that aren't common
print (colours1 ^ colours2)

print (colours1 - colours2)
print (colours2 - colours1)

numbers = [1,1,1,1,2,2,2,23,3,3,34,4,4,5,5,5,6,66,6]

unique_numbers = set(numbers)

print (numbers)
print (unique_numbers)

unique_list = list(unique_numbers)

print (unique_list)



