"""Script 4: unique_inventory.py (Lists vs. Sets & Logical Operators)
Concepts used: Lists, Sets, and/or logical operators, and list iteration.

What it does:

Simulate a game inventory. Start with a list that contains duplicate item names (e.g., ["sword", "shield", "potion", "sword", "potion"]).

Print the raw, total list of items.

Convert that list into a Set to instantly strip out the duplicates, showing the user their unique gear.

Use a loop to check if the user has a "sword" and a "shield" in their unique collection. If they do, print a special message: "Equipped for battle!" Otherwise, print "Missing equipment."""

inventory=["sword", "shield", "potion", "sword", "potion"]

print("Items in inventory:- ",end="")
for items in inventory:
    print(items,end=" ")
print(" ")

unique=set(inventory)

print("Unique Gear:- ",end="")
for items in unique:
    print(items,end=" ")
print(" ")





if("sword" in unique and "shield" in unique):
    print("Equipped for battle!")
else:
    print("Missing Equipment")
    