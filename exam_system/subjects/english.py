'''```python
类名: EnglishExam

等级规则:
  - ≥90优秀，≥75良好，≥60及格，<60不及格

重写方法:
  - print_report_card()  # 打印"听力/阅读/写作分项成绩"标语
```'''

from .base_exam import BaseExam

class EnglishExam(BaseExam):
    def __init__(self, student_name, subject_name, max_score):
        super().__init__(subject_name, max_score, student_name)
        

    def get_grade(self, score):
        if score >= 90:
            return '优秀'
        elif score >= 75:
            return '良好'
        elif score >= 60:
            return '及格'
        else:
            return '不及格'
    

    def print_report_card(self):
        print(f"科目:{self.subject_name}")
        print(f"学生姓名:{self.student_name}")
        print(f"成绩:{self.get_score()}")
        print(f"等级:{self.get_grade(self.get_score())}")
        print(f"加权分:{self.calc_weighted_score(0.7)}")
        print(f"及格率:{self.passing_rate}")
        print(f"听力/阅读/写作分项成绩: {self.get_score()}/{self.max_score}")