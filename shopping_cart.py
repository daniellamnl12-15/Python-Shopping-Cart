from typing import Any

print("Welcome to Zalora! Please enjoy the shopping experience!")\

items = []
prices = []
TOTAL = 0

while True:
    item = input("Enter your item name (press q to quit): ")
    print(f"{item} has been added to the cart")
    if item.lower() == "q":
        break
    else:
        price = float(input("Enter your item price (press q to quit): "))
        items.append(item)
        prices.append(float(price))


print("------ YOUR CART ------")

for item in items:
    print(item)

total = len(items)
print(f"You have {total} items in your cart")

for price in prices:
    TOTAL += price

print(f"Your total is: ${TOTAL:.2f}")

