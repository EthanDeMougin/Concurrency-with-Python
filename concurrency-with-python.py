from datetime import date, datetime

today = date.today()
with open("today.txt", "w") as file:
  file.write(today.isoformat())

with open("today.txt", "r") as file:
  today_string = file.read()

parsed_date = datetime.strptime(today_string, "%Y-%m-%d").date()

print("String from file:", today_string)
print("Parsed date:", parsed_date)
