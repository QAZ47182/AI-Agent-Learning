students = []
while(True):
    studdent_id = input("请输入学号:").strip()
    if studdent_id == "q":
        print("录入结束")
        break
    if not studdent_id:
        print("学号不能为空")
        continue
    duplicate = False
    for student in students:
        if student['id'] == studdent_id:
            duplicate = True
    if duplicate :
        print("学号重复")
        continue
    name = input("请输入姓名:").strip()
    if name == "":
        print("姓名不能为空")
        continue
    try:
        score = int(input("请输入成绩:").strip())
    except ValueError:
        print("请输入整数成绩")
        continue
    else:
        if score < 0 or score > 100:
            print("成绩必须在0-100区间内")
            continue
    student = {'id':studdent_id,'name':name,'score':score}
    students.append(student)

for student in students:
    print(f"id : {student['id']} | name : {student['name']} | score : {student['score']}")
if not students:
    print("无学生记录")
else:
    id = input("请输入要查询的学号:").strip()
    found = False
    for student in students:
        if student['id'] == id:
            print("查找成功")
            print(f"id : {student['id']} | name : {student['name']} | score : {student['score']}")
            found = True
    if found == False:
        print("查找失败,该学生不在记录里")