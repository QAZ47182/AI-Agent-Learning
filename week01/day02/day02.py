name = input("请输入姓名：").strip()
if name == "":
    print("姓名不能为空")
else:
    score = int(input("请输入成绩："))
    if score < 0 or score > 100:
        print("成绩只能为0-100区间内的整数")
    elif score > 90:
        grade = "A"
    elif score > 80:
        grade = "B"
    elif score > 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    elif score < 60:
        grade = "E"
    print(f"name = {name} ,grade = {grade}")