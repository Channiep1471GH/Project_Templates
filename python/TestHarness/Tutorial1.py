"""
First ever python code

"""

import datetime as dt

def calculate_age(birth_date : dt.date):
      today = dt.date.today()
      print (today.year)
      print (birth_date.year)
      age = today.year - birth_date.year
      return age

name = "Channie"
birth_date = dt.date(1967,7,1)
avnish_bd = dt.date(1993,10,30)

print(f"My name is {name} and my age is {calculate_age(birth_date)}")

print(f"Avnish age is {calculate_age(avnish_bd)}")




