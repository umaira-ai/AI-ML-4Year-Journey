marks = [92, 68, 45, 81, 55, 30]
distinction = []
pass_list = []
fail_list = []

for mark in marks:
    if mark >= 75:
        distinction.append(mark)
    elif mark >=50:
        pass_list.append(mark)
    else:
        fail_list.append(mark)

print("Distinction:",distinction)
print("Pass list:",pass_list)
print("Fail list:",fail_list)