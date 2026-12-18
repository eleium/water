#
# student1={
#     'name':'jack',
#     'sex':'male',
#     'age':38,
#     'height':183,
#     'listen':'listen',
#     'write':'write'
#     }
# def listen():
#     print('listen')
#
# def write():
#     print('write')
#
#
# student2={
#     'name':'mick',
#     'sex':'female',
#     'age':27,
#     'height':175,
#     'listen':'listen',
#     'write':'write'
#     }
# def listen():
#     print('listen')
#
# def write():
#     print('write')
#
#
# student3={
#     'name':'peter',
#     'sex':'male',
#     'age':56,
#     'height':160,
#     'listen':'listen',
#     'write':'write'
#     }
# def listen():
#     print('listen')
#
# def write():
#     print('write')
#


class Student:
    """类是用来描述对象的,包括实例对象的属性和方法"""

    # 初始化方法:第一个形参必须是self,代表实例对象.实例化对象的时候,类会把实例化对象当作实参,传入这个第一个位置参数self.
    def __init__(self, a, b, c, d):  # 更多时候写成:(self,name,sex,age,height)
        self.name = a  # self.name=name
        self.sex = b  # self.sex=sex
        self.age = c  # self.age=age
        self.height = d  # self.height=height

    # 实例方法:第一个形参也必须是self,代表实例化对象.
    def listen(self):
        print("listen the video.")
        return "ok."

    def write(self):
        print("write a document.")


s = Student("jack", "male", 38, 183)
print(s.name)  # 实例的属性.
print(s.listen())  # 调用实例化对象的方法,要加上(),当作函数去调用.表示是方法.
s.write()
s.age = 40  # 修改属性的值.只是修改的s的age属性值,不影响其他实例.要想影响所有实例,去修改类属性:Student.age=88.
s.level = "A"  # 可以添加属性.同理,不影响其他实例对象.
print(s.level)
del s.height  # 动态的删除属性.不影响其他实例对象.

Student.age = 88  # 这是修改了类的age属性.会影响全局.但是前面s.age=40,实例s已经改过了,就不受影响.注意类名要大写首字母.
print(s.age)
print(Student.age)

# 类属性改全局、实例属性改自己、实例属性优先于类属性
