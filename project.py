from ast import literal_eval

balance = 0
inventory = []
history = []

# LOAD DATA
try:
    with open("balance.txt", "r") as f:
        balance = float(f.read())
except:
    balance = 0

try:
    with open("inventory.txt", "r") as f:
        data = f.read()
        if data != "":
            inventory = literal_eval(data)
        else:
            inventory = []
except:
    inventory = []

try:
    with open("history.txt", "r") as f:
        data = f.read()
        if data != "":
            history = literal_eval(data)
        else:
            history = []
except:
    history = []

# MENU
while True:
    print("\n===== MENU =====")
    print("1 - Balance")
    print("2 - Add money")
    print("3 - Add item")
    print("4 - Inventory")
    print("5 - History")
    print("6 - Exit")

    choice = input("Choose: ")

    if choice == "1":
        print("Balance:", balance)
        history.append("Checked balance")

    elif choice == "2":
        amount = float(input("Amount: "))
        balance += amount
        history.append(f"Added {amount}")

    elif choice == "3":
        item = input("Item: ")
        inventory.append(item)
        history.append(f"Added item {item}")

    elif choice == "4":
        print("Inventory:")
        for i in inventory:
            print("-", i)

    elif choice == "5":
        print("History:")
        for h in history:
            print("-", h)

    elif choice == "6":
        break

    else:
        print("Invalid")

# SAVE DATA
with open("balance.txt", "w") as f:
    f.write(str(balance))

with open("inventory.txt", "w") as f:
    f.write(str(inventory))

with open("history.txt", "w") as f:
    f.write(str(history))

print("Saved. Bye!")
