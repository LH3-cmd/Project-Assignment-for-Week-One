'''实现以下测试流程：

```
1. 基础得分率计算测试
2. 成绩保存与读取测试
3. 多线程录入测试
4. 设置及格率为 0.65
5. 语文测试（创建、录入成绩、查看作文分、评定等级、保存记录）
6. 数学测试（创建、录入成绩、设置附加分、查看加权分、保存记录）
7. 英语测试（创建、录入成绩、打印分项成绩单、评定等级、保存记录）
8. 优秀学生筛选测试（用字典 + 列表推导式）
9. 成绩单生成器测试
10. 批量统计多态测试（3门学科各1份答卷，遍历调用 calc_weighted_score）'''

from subjects import BaseExam, ChineseExam, MathExam, EnglishExam
from grade_utils import (
    calc_percentage,
    save_record,
    read_all_records,
    get_excellent_students,
    report_card_generator,
    multi_thread_input_test,
    input_score_thread_safe,
    student_records,
)


def main():
    print("=" * 60)
    print("欢迎来到学生管理系统")
    print("=" * 60)

    # 1. 基础得分率计算测试
    print("\n--- 1. 基础得分率计算测试 ---")
    chinese_exam = ChineseExam("张三", "语文", 150, 55)
    chinese_exam.input_score(132)
    score = chinese_exam.get_score()
    percentage = calc_percentage(score, chinese_exam.max_score)
    print(f"{chinese_exam.student_name}的{chinese_exam.subject_name}成绩: {score}/{chinese_exam.max_score}")
    print(f"得分率: {percentage:.2f}%")

    # 2. 成绩保存与读取测试
    print("\n--- 2. 成绩保存与读取测试 ---")
    save_record(f"{chinese_exam.student_name}的{chinese_exam.subject_name}成绩是{score}分")
    records = read_all_records()
    print("已保存的成绩记录:")
    for record in records:
        print(record.strip())

    # 3. 多线程录入测试
    print("\n--- 3. 多线程录入测试 ---")
    multi_thread_input_test()

    # 4. 设置及格率为 0.65
    print("\n--- 4. 设置及格率为 0.65 ---")
    BaseExam.set_passing_rate(0.65)
    print(f"及格率已设置为: {BaseExam.passing_rate}")

    # 5. 语文测试（创建、录入成绩、查看作文分、评定等级、保存记录）
    print("\n--- 5. 语文测试 ---")
    chinese = ChineseExam("李四", "语文", 150, 58)
    chinese.input_score(140)
    print(f"学生姓名: {chinese.student_name}")
    print(f"科目: {chinese.subject_name}")
    print(f"成绩: {chinese.get_score()}")
    print(f"作文分: {chinese.essay_score}")
    print(f"等级: {chinese.get_grade(chinese.get_score())}")
    chinese.print_report_card()
    save_record(f"{chinese.student_name}的{chinese.subject_name}成绩是{chinese.get_score()}分，作文分{chinese.essay_score}")

    # 6. 数学测试（创建、录入成绩、设置附加分、查看加权分、保存记录）
    print("\n--- 6. 数学测试 ---")
    math = MathExam("王五", "数学", 150, 5)
    math.input_score(135)
    print(f"学生姓名: {math.student_name}")
    print(f"科目: {math.subject_name}")
    print(f"成绩: {math.get_score()}")
    print(f"附加分: {math.get_bonus_points()}")
    math.set_bonus_points(8)
    print(f"设置附加分后: {math.get_bonus_points()}")
    print(f"加权分(70%): {math.calc_weighted_score(0.7)}")
    math.print_report_card()
    save_record(f"{math.student_name}的{math.subject_name}成绩是{math.get_score()}分，附加分{math.get_bonus_points()}")

    # 7. 英语测试（创建、录入成绩、打印分项成绩单、评定等级、保存记录）
    print("\n--- 7. 英语测试 ---")
    english = EnglishExam("赵六", "英语", 100)
    english.input_score(85)
    print(f"学生姓名: {english.student_name}")
    print(f"科目: {english.subject_name}")
    print(f"成绩: {english.get_score()}")
    print(f"等级: {english.get_grade(english.get_score())}")
    english.print_report_card()
    save_record(f"{english.student_name}的{english.subject_name}成绩是{english.get_score()}分")

    # 8. 优秀学生筛选测试（用字典 + 列表推导式）
    print("\n--- 8. 优秀学生筛选测试 ---")
    student_records["张三"] = {"语文": 140, "数学": 145, "英语": 92}
    student_records["李四"] = {"语文": 130, "数学": 135, "英语": 85}
    student_records["王五"] = {"语文": 138, "数学": 142, "英语": 91}
    excellent_students = get_excellent_students(student_records, 0)
    print(f"优秀学生列表: {excellent_students}")

    # 9. 成绩单生成器测试
    print("\n--- 9. 成绩单生成器测试 ---")
    for line in report_card_generator(student_records.keys()):
        print(line)

    # 10. 批量统计多态测试（3门学科各1份答卷，遍历调用 calc_weighted_score）
    print("\n--- 10. 批量统计多态测试 ---")
    exams = [
        ChineseExam("小明", "语文", 150, 56),
        MathExam("小红", "数学", 150, 6),
        EnglishExam("小刚", "英语", 100)
    ]
    for exam in exams:
        if isinstance(exam, ChineseExam):
            exam.input_score(135)
        elif isinstance(exam, MathExam):
            exam.input_score(140)
        else:
            exam.input_score(88)
        print(f"{exam.student_name}的{exam.subject_name}加权分(70%): {exam.calc_weighted_score(0.7)}")

    print("\n" + "=" * 60)
    print("所有测试完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
