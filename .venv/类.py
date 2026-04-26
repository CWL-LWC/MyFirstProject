#子类父类继承调用
#螺狮粉的传承
class Father:
    def __init__(self):
        self.kongfu='古法螺狮粉配方'
    def make(self):
        print(f"{self.kongfu}制作螺狮粉")
#去机构
class School:
    def __init__(self):
        self.kongfu='机构螺狮粉配方'
    def make(self):
        print(f"{self.kongfu}制作螺狮粉")
class Student(Father, School):
    def __init__(self):
    #重写父类
        self.kongfu='独创螺狮粉配方'
    def make(self):
        print(f"{self.kongfu}制作螺狮粉")
#调用父类功能
    #父类名.父类函数名（self）#精准调用
    #super().父类函数名（）#只访问最近的若没有则报错
    def make_Father(self):
        Father.__init__(self)#如果没有这个的话panda。make_Father就会输出独创的，
        Father.make(self)


panda=Student()
panda.make()
panda.make_Father()
