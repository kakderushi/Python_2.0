class Student:
    
    def __init__(self,m1,m2):
        self.m1=m2
        self.m2=m2
        # same methods name but use differnet parameters is called as method overloading
    def sum(self,a=None,b=None,c=None):
        s=0
        if a!=None and b!=None and c!=None:
            s=a+b+c
        elif a!=None and b!=None:
            s=a+b
        else:
            s=a
        return s
    
s1=Student(58,68)
print(s1.sum(12,24))
        