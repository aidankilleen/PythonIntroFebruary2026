# wc.py
import os
import sys

print ("Word Counter")

if len(sys.argv) < 2:
    print ("Usage:")
    print ("python wc.py FILE")
    print ("print the number of lines, words and characters in the file")
    exit()

filename = sys.argv[1]

if not os.path.exists(filename):
    print (f"file {filename} not found")
    exit()
    
with open(filename) as fd:

    lines = fd.readlines()
    line_count = len(lines)

    character_count = 0
    word_count = 0

    for line in lines:
        words = line.split()
        word_count += len(words)
        character_count += len(line)

# with will automatically close the file when the block is ended

print (f"Line count:{line_count}")
print (f"Word count:{word_count}")
print (f"Character count:{character_count}")

