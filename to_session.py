import time
from calendar import isleap

def is_leap_year(year):
    return isleap(year)
    
def days_in_month(month, is_leap):
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        return 29 if is_leap else 28
    return 0

name = input("What's your name?: ")
age = int(input("Input your age: "))
current_time = time.localtime(time.time())
current_year = current_time.tm_year
current_month = current_time.tm_mon
current_day = current_time.tm_mday

birth_year = current_year - age
total_months = age * 12 + current_month

total_days = 0
for year in range(birth_year, current_year):
    if is_leap_year(year):
        total_days += 366
    else:
        total_days += 365

is_leap = is_leap_year(current_year)
for month in range(1, current_month):
    total_days += days_in_month(month, is_leap)

total_days += current_day

print(f"{name}'s age is {age} years or ", end="")
print(f"{total_months} months or {total_days} days")


