"""Script 2: interest_simulator.py (While Loops & Format Specifiers)
Concepts used: while loops, assignment operators, and decimal place format specifiers (:.2f).

What it does:

Expand on Bro Code's compound interest calculator. Ask the user for an initial investment amount, an annual interest rate, and a target goal amount.

Use a while loop to simulate year-by-year growth.

Every iteration represents one year. Add the interest to the principal and print the current balance formatted to exactly 2 decimal places.

Stop the loop automatically the moment the balance hits or exceeds the user's target goal, and print how many years it took."""

import math

print("Hello , welcome to the interest calculator")
initial_investment=float(input("How Much would you like to put in as inital investment\n"))
rate_of_interest=float(input("Enter the rate of interest\n"))
target_goal=float(input("Enter target goal amount\n"))

year=1
amount=0

if(target_goal<initial_investment):
    print("dawg you want to lose your money or sum?")
else:
    while(target_goal>amount):
        amount=initial_investment*pow((1+rate_of_interest/100),year)
        print(f"Year {year}: Amount:-{amount:.2f}")
        year+=1



    






