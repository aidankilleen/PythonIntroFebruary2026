# range_investigation.py

r = range(5)

for n in r:
    print (n)
print ("*" * 50)

# start is inclusive
# stop is exclusive
for n in range(1, 5):
    print (n)

print ("*" * 50)
for n in range(1, 10, 2):
    print (n)

print ("*" * 50)
for n in range(10, 1, -2):
    print (n)
