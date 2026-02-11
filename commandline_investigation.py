# commandline_investigation.py

import sys

print ("Command Line Investigation")

if len(sys.argv) < 2:
    print ("Usage:")
    print ("python commandline_investigation.py FILE")
    exit(-1)

print (sys.argv)
filename = sys.argv[1]
print (filename)

fd = open(filename)
lines = fd.readlines()
print (f"There are {len(lines)} lines in the file" )

fd.close()





