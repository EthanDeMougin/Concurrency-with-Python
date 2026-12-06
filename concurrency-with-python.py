from datetime import date, datetime

today = date.today()
with open("today.txt", "w") as file:
  file.write(today.isoformat())

with open("today.txt", "r") as file:
  today_string = file.read()

