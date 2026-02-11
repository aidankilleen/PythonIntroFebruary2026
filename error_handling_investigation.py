# error_handling_investigation.py
from random import randint

a = 10
b = 0
numbers = [1, 2, 3, 4]
number = "ninety nine"

r = randint(1, 5)
answer = 0
try:
    if r == 1:
        answer = int(number)
    elif r == 2:
        answer = numbers[4]
    elif r == 3:    
        answer = a / b
    elif r == 4:
        raise NotImplementedError("not implemented yet")
    else:
        answer = 42
except ZeroDivisionError as zde:
    print ("Zero division")
    answer = 1
except IndexError:
    print ("index out of range")
    answer = numbers[-1]
except Exception as ex:
    print ("something went wrong")
    print (ex)
finally:
    # finally block gets called no matter what - exceptions or not
    print (f"The answer is {answer}")
    
print ("finished")









# exception handling - glass is half full

# try:
#     DoSomething()
#     DoSomethingElse()
# except NetworkError:
#     pass
# except UserError:
#     pass
# except ParameterError:
#     pass




# c - style error handling (glass is half empty)
# r = DoSomething()
# if r == -1:
#     print ("network error")
# elif r == -2:
#     print ("user error")
# elif r == -3:
#     print ("parameter error")
# else:
#     print ("no error")

# r = DoSomethingElse()

# if r == -1:
#     print ("network error")
# elif r == -2:
#     print ("user error")
# elif r == -3:
#     print ("parameter error")
# else:
#     print ("no error")

