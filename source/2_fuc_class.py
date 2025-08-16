import datetime

def calc_sum(a,b):
    return a+b

value = calc_sum(2,3)

print(value)

# Class
class SuperMan():
    def __init__(self, name,capability):
        self.name = name
        self.capability = capability
        self.value = 0      #默认值
        self.creation_time = datetime.datetime.now()

    def set_value(self,value):
         self.value = value
    def get_capability(self,seq):
        if seq in range(len(self.capability)):
            return self.capability[seq]
        else:
            return None #"None"

zhizhuxia = SuperMan("zhizhuxia",["隐身","穿越","喷火"])
cur_capability = zhizhuxia.get_capability(4)
print(cur_capability)
print(zhizhuxia.creation_time)

zhizhuxia.set_value(90)
print(zhizhuxia.value)

# 继承

class MachineSuperMan(SuperMan):
    def __init__(self,name,capability,machine_type):
        super().__init__(name,capability)
        self.machine_type = machine_type

    def get_capability_machine_type(self):
        return self.machine_type

robot_xiaoxin = MachineSuperMan("xiaoxin",["隐身","穿越","喷火"],"Robot")

#调用父类方法
robot_xiaoxin.set_value(100)

#调用子类方法
robot_type = robot_xiaoxin.get_capability_machine_type()
print(robot_type)

