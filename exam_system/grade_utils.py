'''
**全局变量要求**：

- `student_records = {}`  # 全局共享成绩字典，格式：{"张三": {"语文": 0, "数学": 0}}
- `record_lock = threading.Lock()`

1. check_valid_score(score, max_score)  → 校验成绩是否在合法范围（0~满分）
2. calc_percentage(score, max_score)    → 计算得分率 = 分数/满分 × 100%
3. save_record(record_info)             → 使用 with 追加写入 exam_records.txt
4. read_all_records()                   → 使用 with 读取全部成绩记录
5. get_excellent_students(score_dict, threshold)  → 列表推导式筛选达到优秀的学生
6. report_card_generator(student_list)  → 生成器，yield 格式化成绩单字符串
7. input_score_thread_safe(student_name, subject, score)  → 线程锁安全录入成绩
8. multi_thread_input_test()            → 创建2个线程并发录入测试
'''

import threading
import time


#全局变量
student_records = {}
record_lock = threading.Lock()

#这个模块是工具模块，我们现在开始编写这些通用模块
#1校验成绩是否在合法范围（0~满分）
def check_valid_score(score, max_score):  #0~满分才是合法成绩
    #只不过需要注意区别，语文和数学满分才是150，英语满分是100
    if 0 <= score <= max_score:
        return True
        print("成绩合法")
    else:
        return False
        print("成绩不合法")

#2计算得分率 = 分数/满分 × 100%
def calc_percentage(score, max_score):
    percent_defen = score / max_score * 100
    return percent_defen
    print(f"该科目得分率为{percent_defen:.2f}%")

#3使用 with 追加写入 exam_records.txt
def save_record(record_info):
    with open("exam_records.txt", "a", encoding="utf-8") as f:
        f.write(record_info + "\n")
        print("成绩已保存")

#4使用 with 读取全部成绩记录
def read_all_records():
    with open("exam_records.txt", "r", encoding="utf-8") as f:
        return f.readlines()
        print("已读取全部成绩记录")

#5列表推导式筛选达到优秀的学生
def get_excellent_students(score_dict, threshold): #根据要求游戏学生标准：语文 >= 135 数学 >= 140 英语 >= 90
    student_excellent = [student for student, scores in score_dict.items() if scores['语文'] >= 135 and scores['数学'] >= 140 and scores['英语'] >= 90]
    return student_excellent
    print(f"优秀的学生有{student_excellent}")

#6生成器，yield 格式化成绩单字符串
def report_card_generator(student_list):
    for student in student_list:
        yield f"{student}的语文成绩是{student_records[student]['语文']}分"
        yield f"{student}的数学成绩是{student_records[student]['数学']}分"
        yield f"{student}的英语成绩是{student_records[student]['英语']}分"
        yield f"{student}的总成绩是{student_records[student]['语文'] + student_records[student]['数学'] + student_records[student]['英语']}分"
        yield f"{student}的总得分率为是{calc_percentage(student_records[student]['语文'] + student_records[student]['数学'] + student_records[student]['英语'], 300):.2f}%"
        yield f"-----------------"

#7线程锁安全录入成绩
def input_score_thread_safe(student_name, subject, score):
    with record_lock:
        if check_valid_score(score, 150 if subject in ["语文", "数学"] else 100):
            if student_name not in student_records:
                student_records[student_name] = {"语文": 0, "数学": 0, "英语": 0}

            student_records[student_name][subject] = score
            save_record(f"{student_name}的{subject}成绩是{score}分")
        else:
            print("成绩不合法")

#8创建2个线程并发录入测试
def multi_thread_input_test():
    student_scores = [
        ("张三", "语文", 140),
        ("李四", "数学", 150)
    ]
    #创建线程
    threads = [] #先来一个线程列表

    #创建循环线程
    for student_name, subject, score in student_scores:
        thread = threading.Thread(target = input_score_thread_safe, args = (student_name, subject, score))
        threads.append(thread)

    #使用循环启动所有线程
    for thread in threads:
        thread.start()
    
    #使用循环等待所有线程结束
    for thread in threads:
        thread.join()
    
    #打印成绩
    for student in student_records:
        print(f"{student}的语文成绩是{student_records[student]['语文']}分")
        print(f"{student}的数学成绩是{student_records[student]['数学']}分")
        print(f"{student}的英语成绩是{student_records[student]['英语']}分")
        print(f"{student}的总成绩是{student_records[student]['语文'] + student_records[student]['数学'] + student_records[student]['英语']}分")
        print(f"{student}的总得分率为是{calc_percentage(student_records[student]['语文'] + student_records[student]['数学'] + student_records[student]['英语'], 300):.2f}%")
        print(f"-----------------")



'''
if __name__ == "__main__":
    # 1. 测试修复后的多线程录入
    print("--- 测试多线程录入 ---")
    multi_thread_input_test()
    time.sleep(0.5) # 确保线程执行完毕
    
    # 2. 测试读取记录
    print("\n--- 测试读取记录 ---")
    print(read_all_records())
    
    # 3. 测试生成器
    print("\n--- 测试成绩单生成器 ---")
    for line in report_card_generator(student_records.keys()):
        print(line)
        
    # 4. 测试优秀学生筛选
    print("\n--- 测试优秀学生筛选 ---")
    print(get_excellent_students(student_records, 0))


    '''