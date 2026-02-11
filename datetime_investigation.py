# datetime_investigation.py


from datetime import date


dt = date.today()

print (dt)

print (dt.day)
print (dt.month)
print (dt.year)

start_of_year = date(2026, 1, 1)

print (dt - start_of_year)

