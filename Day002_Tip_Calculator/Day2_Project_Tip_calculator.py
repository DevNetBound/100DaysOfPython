
# '''Here are the messages asking the user for information.'''
welcome_message = "Welcome to the tip calculator."
bill_question = "What was the total bill?\n"
tip_question = "What was the total tip percentage?\n"
people_question = "How many people to split the bill?\n"

# '''Here the messages are delivered.'''
print(welcome_message)
bill_amount = input(f"{bill_question}")
tip_amount = input(f"{tip_question}")
people_amount = input(f"{people_question}")

# ''' We have to make sure every data type is a 'number' aka an 'integer' or 'float''''
# An 'integer' doesn't use decimal places. A 'float' does.
total_b = float(bill_amount)

# Needed to change total_t to total_t_int,
# so I could use the name 'total_t' for the actual
# tip and not just the 'input' from above.

total_t_int = float(tip_amount)
total_p = int(people_amount)
total_t = round(((total_t_int / 100) * total_b), 2)

# How much tip and bill each person is expected to pay.
tip_pay = round((total_t/total_p), 2)
bill_pay = round((total_b/total_p), 2)

# Tally the total with two zeros.
total = round((tip_pay + bill_pay), 2)
# It didn't round to 2 zeros... The round function didn't work
# total = round((tip_pay + bill_pay), 2) doesn't add two zeros at the end.

# Below the "{:.2f}".format() function adds 2 decimal places.
# Unlike, the round() function, which is not a formatting function.
final_total_b = "{:.2f}".format(total_b)
final_total_t = "{:.2f}".format(total_t)
final_tip_pay = "{:.2f}".format(tip_pay)
final_bill_pay = "{:.2f}".format(bill_pay)
final_total = "{:.2f}".format(total)

# Create some statements to make the output readable.
result = f"Each person should pay: ${final_total})"

print(f"The total amount of the bill is ${final_total_b}.")
print(f"The total amount of the tip is ${final_total_t}.")
print(f"The total amount of people is {total_p}.")
print(f"\nExpected tip per person is ${final_tip_pay} and \nexpected bill per person is ${final_bill_pay}.")

print(result)

print(" \nThis is if everyone bought the exact same meal at the same value, "
      "otherwise in reality, everyone only really wants to pay their fair share.")

# I didn't notice the {:.2f}.format(total) was needed to make sure there are 2 zeros after decimal place.
