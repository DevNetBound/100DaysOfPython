# import smtplib

# my_email = "devnetbound.a@gmail.com"
# password = "xxxx"

# with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
#     connection.starttls()
#     connection.login(user=my_email, password=password)
#     connection.sendmail(
#         from_addr=my_email, 
#         to_addrs=my_email, 
#         msg="Subject:Hello\n\nThis is the body of my email."
#         )

# connection.close()

# import datetime as dt

# now = dt.datetime.now()
# year = now.year
# month = now.month
# day_of_week = now.weekday()
# print(day_of_week)

# date_of_birth = dt.datetime(year= 1990, month=12, day=12)
# print(date_of_birth)

import smtplib
import datetime as dt
import random

MY_EMAIL = "devnetbound.a@gmail.com"
MY_PASSWORD = "xxxx"

now = dt.datetime.now()
weekday = now.weekday()

if weekday == 5:
    with open("day-32-1-exercise/quotes.txt") as quote_file:
        all_quotes = quote_file.readlines()
        quote = random.choice(all_quotes)
    
    print(quote)

    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL, 
            to_addrs=MY_EMAIL, 
            msg=f"Subject:Monday Motivation\n\n{quote}")
    pass
