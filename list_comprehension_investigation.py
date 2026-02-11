# list_comprehension_investigation.py



from random import shuffle


numbers = [1, 2, 3, 5, 4, 7, 6, 10, 9, 8]

# non-pythonic way
even_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print (even_numbers)       

# pythonic way - use a list comprehension
even_numbers = [number for number in numbers if number % 2 == 0]
print (even_numbers)       

odd_numbers = [number for number in numbers if number % 2 == 1]
print (odd_numbers)


names = ["alice", "bob", "carol", "dan"]

modified_names = [name.capitalize() for name in names]
print (names)
print (modified_names)


products = ["pen", "pencil", "biro", "crayon"]
colours = ["red", "green", "blue"]

product_combinations = [f"{colour} {product}".title() 
                            for colour in colours 
                            for product in products]

print (product_combinations)


# playing cards
suits = ["H", "S", "D", "C"]
values = ["A"] + [f"{n}" for n in range(2,11)] + ["J", "Q", "K"]

print (suits)
print (values)

# create 52 unique cards
cards = [f"{value}{suit}" for suit in suits for value in values]
print (cards)

# shuffle the cards
shuffle(cards)
print (cards)

# deal 2 hands of 5 cards
hand1 = cards[:10:2]
hand2 = cards[1:10:2]
print (hand1)
print (hand2)














