item = input("Enter item name:")
price = input("Enter price in Rs.:")

with open("expense_notes.txt","a")as file:
    file.write(f"Item: {item}|Price: Rs.{price}\n")

with open("expense_notes.txt","r")as file:
    print("\n--- my saved expenses ---")
    print(file.read())