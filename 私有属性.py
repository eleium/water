class Hh:
    def __init__(self, name, age):
        # 设置私有属性
        self.__name = name
        self.__age = age

    # def get_name(self):
    #     print(self.__name)
    #     return self.__name

    def set_age(self, newvalue=30):  # 改变私有属性的值,所以把要改的属性对应的参数添加进来
        self.__age = newvalue  # 构造时初始化，之后方法可修改并覆盖”,比如:self.__age=40,则40将覆盖newvalue.
        print(self.__age)
        return self.__age


h = Hh("jack", "20")
# h.get_name()
h.set_age(50)  # --->50
