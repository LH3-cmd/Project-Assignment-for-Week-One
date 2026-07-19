'''### 任务2：考试抽象基类（subjects/base_exam.py）

```python
类名: BaseExam (ABC)

类属性:
  - passing_rate = 0.6  # 及格率（60%）

实例属性:
  - subject_name: str   # 学科名称
  - max_score: float    # 满分值
  - student_name: str   # 学生姓名
  - __score: float      # 私有成绩，默认0

方法:
  - __init__(subject_name, max_score, student_name)
  - get_score() → float
  - input_score(score)                    # 录入成绩，超出满分抛异常
  - set_passing_rate(cls, rate)           # 类方法
  - check_student_name(name) → bool       # 静态方法
  - get_grade(score) → str                # 抽象方法（子类必须实现等级规则）
  - calc_weighted_score(weight) → float   # 计算加权分（如期末占70%）
  - print_report_card()                   # 通用成绩单打印
```'''

from abc import ABC, abstractmethod
class BaseExam (ABC):
    passing_rate = 0.6 #及格率60%
    def __init__(self, subject_name, max_score, student_name):
        self.subject_name = subject_name
        self.max_score = max_score
        self.student_name = student_name
        self.__score = 0  #防止篡改
    
    #获取成绩
    def get_score(self):
        return self.__score
    
    #录入成绩超出满分抛异常
    def input_score(self, score):
        if score > self.max_score:
            raise ValueError(f"成绩不能超过满分{self.max_score}")
        self.__score = score
    
    #类方法
    @classmethod
    def set_passing_rate(cls, rate):
        cls.passing_rate = rate
    
    #静态方法
    @staticmethod
    def check_student_name(name):
        return name.strip() != ""
    
    #抽象方法
    @abstractmethod
    def get_grade(self, score):
        pass

    #计算加权分 例如期末成绩占70%
    def calc_weighted_score(self, weight):
        return self.__score * weight

    #通用成绩单打印
    def print_report_card(self):
        print(f"科目:{self.subject_name}")
        print(f"学生姓名:{self.student_name}")
        print(f"成绩:{self.__score}")
        print(f"等级:{self.get_grade(self.__score)}")
        print(f"加权分:{self.calc_weighted_score(0.7)}")
        print(f"及格率:{self.passing_rate}")