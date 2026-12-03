records = []
while(True):
    print("====学生成绩录入系统===")
    print("1.录入成绩")
    print("2.查看成绩明细")
    print("3.查看成绩统计")
    print("0.退出")
    choice = input("请选择:").strip()
    if choice == "1":
        print("开始录入:")
        while(True):
            name = input("请输入姓名(按q结束):")
            if name == "q":
                print("录入结束")
                break
            if name == "":
                print("姓名不能为空")
                continue
            while(True):
                try:
                    score = int(input("请输入成绩:").strip())
                except ValueError:
                    print("请输入整数")
                    continue
                if score < 0 or score > 100:
                    print("成绩只能在0-100区间内")
                    continue
                records.append([name,score])
                break
    elif choice == "2":
        if len(records) == 0:
            print("暂无成绩记录。")
            continue
        print("查看明细:")
        for record in records:
            name = record[0]
            score = record[1]
            print(f"name : {name},score : {score}")
    elif choice == "3":
        if len(records) == 0:
                print("暂无成绩记录。")
                continue
        print("查看统计:")
        scores = []
        passed_count = 0
        for record in records:
            scores.append(record[1])
            if record[1] >= 60:
                passed_count += 1
        total_count = len(scores)
        failed_count = total_count - passed_count
        highest = max(scores)
        lowest = min(scores)
        average = sum(scores) / total_count
        print("/n成绩汇总")
        print(f"最高成绩{highest}")
        print(f"最低成绩{lowest}")
        print(f"平均成绩{average:.2f}")
        print(f"合格人数{passed_count}")
        print(f"不合格人数{failed_count}")
    elif choice == "0":
        print("退出程序")
        break
    else:
        print("请输出0,1,2,3")
