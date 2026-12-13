expenses = {}

while True:
    item = input("Enter expenses item( or 'done' to finish):")

    if item == "done":
        break

    cost = int(input("Enter cost in RS.:"))
    expenses[item] = cost

print("Your expenses:",expenses)
print("Your total cost:",sum(expenses.values()))
print("Average cost:",sum(expenses.values()) / len(expenses))