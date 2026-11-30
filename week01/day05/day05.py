records = []

while(True):
    name = input("请输入姓名(输入q结束录入):").strip()
    if name == "":
        print("姓名不能为“ ”")
        continue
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
scores = []
passed_count = 0
for record in records:
    name = record[0]
    score = record[1]
    scores.append(score)
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "D"
        failed_count += 1
    print(f"{name}:{score},等级为{grade}")

total_count = len(scores)
if total_count == 0:
    print("无成绩记录")
else:
    average = sum(scores) / total_count
    highest = max(scores)
    lowest = min(scores)
    passed_count = total_count - failed_count
    print("/n成绩汇总")
    print(f"最高成绩{highest}")
    print(f"最低成绩{lowest}")
    print(f"平均成绩{average:.2f}")
    print(f"合格人数{passed_count}")
    print(f"不合格人数{failed_count}")
