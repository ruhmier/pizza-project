# Pizza Ordering System - Iteration 1
# Core Ordering Functionality

print("Welcome to the Python Pizza Place!")

#1. - Size Selection
#.upper to capitalize user input if not capitalized
size = input("What size pizza would you like? S, M, or L: ").upper()

#2. - Topping Selections
add_pepperoni = input("Would you like pepperoni? Y or N: ").upper()
extra_cheese = input("Would you like extra cheese? Y or N: ").upper()

#3. - Price Calculation
bill = 0

if size == 'S':
    bill = 15
elif size == 'M':
    bill = 20
elif size == 'L':
    bill = 25
else:
    print("Invalid size selected. Defaulting to a small pizza as base price.")
    bill = 15

#4. - Add Pepperoni Price
if add_pepperoni == 'Y':
    if size == 'S':
        bill += 2
    else:
        bill += 3

#5. - Add Extra Cheese Price
if extra_cheese == 'Y':
    bill += 1

#6. - Order Summary
print(f"Your final bill is: ${bill}.")
