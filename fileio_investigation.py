# fileio_investigation.py

# read a file
fd = open("somefile.txt")
lines = fd.readlines()
print (lines)
fd.close()

# write a file
fd = open("copyofsomefile.txt", "w")
for line in lines:
    fd.write(f"Copy:{line}")
fd.close()