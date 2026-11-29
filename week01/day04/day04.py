records = []
while(True):
    name = input("请输入姓名(输入q结束录入):").strip()
    if name == "":
        print("姓名不能为“ ”")
    if name == "q":
        print("录入完毕")
        break
    while(True):
        try:
            score = int(input("请输入成绩:").strip())
        except ValueError:
            print("请输入整数成绩,例如80")
            continue
        else :
            if score < 0 or score > 100:
                print("成绩只能在0-100区间内")
                continue
        
        records.append([name,score])
        break

for record in records:
    name = record[0]
    score = record[1]
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "D"
    print(f"{name}:{score},等级为{grade}")



            
