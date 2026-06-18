class Student:

    def __init__(self,name,roll,marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def to_dict(self):
        obj = {
            "name" : self.name,
            "roll" : self.roll,
            "marks" : self.marks
        }
        return obj
