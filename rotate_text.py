# rotate_text.py


from time import sleep

message = "This is some test text"
message += " " * len(message)

print (message, end="\r")

for i in range(200):
    message = message[1:]+message[0]
    print (message, end="\r")
    sleep(0.1)


