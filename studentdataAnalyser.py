class Student:
    def __init__(self,roll,name,mathematics,physics,chemistry):
        self.roll=roll
        self.name=name
        self.mathematics=mathematics
        self.physics=physics
        self.chemistry=chemistry


    def total(self):

        return self.mathematics + self.physics + self.chemistry
    

    def average(self):
        totalmarks=self.total()
        return totalmarks/3   

    def grade(self):
        avg=self.average()
        if avg >= 90:
            grade="A"
        elif avg >= 75:
            grade="B"
        elif avg >= 60:
            grade="C"
        elif avg>=50:
            grade="D"
        elif avg >= 34:
            grade="E"
        elif avg<=33:
            grade="F"
        return grade    

        
          
        
              





