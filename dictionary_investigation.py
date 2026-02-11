# dictionary_investigation.py


d = {
    "name": "Alice", 
    "email": "alice@gmail.com",
    "id": 12345
}
print (d["name"])
print (d["id"])

print (d)

for key in d:
    print (key, d[key])

print (d.keys())
print (d.values())

# dictionaries are mutable
d["phone"] = "087 1234567"

print (d)

d["1"] = "does this work?"

# dictionaries are used extensively in python
# watch out for {key:value,....} 















