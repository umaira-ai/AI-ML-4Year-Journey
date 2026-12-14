subject_marks = {}

while True:
    subject = input("Enter subject(or 'done'):")
    if subject == "done":
        break
    mark = int(input("Enter mark:"))
    subject_marks[subject] = mark

print("Saved so far:",subject_marks)

distinction = []
passed = []
failed = []

for subject,mark in subject_marks.items():
    if mark >= 75:
        distinction.append(subject)
    elif mark >= 50:
        passed.append(subject)
    else:
        failed.append(subject)

print("Distinction:",distinction)
print("Passed:",passed)
print("Failed:",failed)


total_marks = sum(subject_marks.values())
percentage = round(total_marks / len(subject_marks),2)

print("---FINAL REPORT---")
print("Overall percentage",percentage,"%")