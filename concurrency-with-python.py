from datetime import date, datetime

today = date.today()
with open("today.txt", "w") as file:
  file.write(today.isoformat())
