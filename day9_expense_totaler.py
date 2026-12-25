

with open("clean_expenses.txt","a")as file:
    item = input("Enter item: ")
    price = int(input("Enter price:"))
    file.write(f"{item},{price}\n")

total = 0 
with open("clean_expenses.txt","r") as file:
    for line in file:
        parts = line.strip().split(",")
        total = total + int(parts[1])

print("Total price",total)