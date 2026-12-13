marks = [45, 88, 32, 76, 91, 49]
passed_marks = []
failed_marks = []

for mark in marks:
    if mark >= 50:
        passed_marks.append(mark)
    else:
        failed_marks.append(mark)

print("Passed marks:",passed_marks)
print("Failed marks:",failed_marks)
print("passed count",len(passed_marks))
