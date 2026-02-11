import numpy as np

arr = np.array([1, 2, 3])

m1 = np.random.randint(1, 100, [5, 5])
m2 = np.random.randint(1, 100, [5, 5])

print (arr)

print (m1)
print (m2)
print (m1 + m2)

lst = np.random.randint(1, 100, 12)
print (lst)

print (lst.reshape([3, 4]))

rng = range(1, 17)
rng = np.array(rng).reshape([4, 4])

print (rng)

print (rng[2][2])
print (rng[2:3])    # row with index 2
print (rng[:, 2:3]) # column with index 2

print (rng)
print (rng[1:3, 1:3])

rnd = np.random.randint(1, 100, 50)

print (rnd)
print (rnd.sort())
print (rnd)

print (rng)
print (rng.T)

