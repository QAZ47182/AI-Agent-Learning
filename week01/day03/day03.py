while(True):
    name = input("请输入姓名(按q结束):").strip()
    if name == "q":
        print("录入结束")
        break
    while(True):
        Score = input("请输入成绩:").strip()
        try:
            score = int(Score) 
        except ValueError:
            print("请输入整数,例如18")
            continue
        else :
            if score < 0 or score > 100:
                print("成绩必须在0-100之间")
                continue
            elif score >= 90:
                grade = "A"
            elif score >= 80:
                grade = "B"
            elif score >= 60:
                grade = "C"
            else:
                grade = "D"
            print(f"{name}的成绩是{grade}")
            break
