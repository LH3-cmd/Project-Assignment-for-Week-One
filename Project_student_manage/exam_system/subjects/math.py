'''```python
类名: MathExam

私有属性:
  - __bonus_points = 0  # 附加分

配套方法:
  - get_bonus_points()  # getter
  - set_bonus_points(points)  # setter

等级规则:
  - ≥140优秀，≥120良好，≥90及格，<90不及格

重写方法:
  - calc_weighted_score(weight)  # 数学加权分计算包含附加分'''

from .base_exam import BaseExam

class MathExam(BaseExam):
    def __init__(self, student_name, subject_name, max_score, bonus_points=0):
        super().__init__(subject_name, max_score, student_name)
        self.__bonus_points = bonus_points
    
    #获取附加分
    def get_bonus_points(self):
        return self.__bonus_points
    
    def set_bonus_points(self, points):
        self.__bonus_points = points
    
    def calc_weighted_score(self, weight):
        return self.get_score() * weight + self.__bonus_points
    
    def get_grade(self, score):
        if score >= 140:
            return '优秀'
        elif score >= 120:
            return '良好'
        elif score >= 90:
            return '及格'
        else:
            return '不及格'
