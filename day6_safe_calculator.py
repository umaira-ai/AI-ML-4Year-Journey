while True:
    try:
        total = int(input("Enter total classes:"))
        attended = int(input("Enter attended classes:"))

        percentage = attended/total * 100
        print("Attendence",round(percentage,2),"%")

        if percentage >= 75:
            print("You are eligible")
        else:
            print("You are not eligible")
        break

    except(ValueError):
        print("Please enter a number only!")