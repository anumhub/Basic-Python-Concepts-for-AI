# inheritance is acquiring properties of parent class
from OoopsDemo import Calculator


class ChildImpl(Calculator):
    num2 = 200

    def __init__(self):
        Calculator.__init__(self,2,10)

    def getCompleteData(self):
        return self.num2 + self.num + self.add()

obj = ChildImpl()
print(obj.getCompleteData())