# 类的继承和重写是类的重要的应用.除了继承后可以更改父类的属性和方法,还可以添加属于子类的方法和属性.
# 关键区别：
# 继承：子类自动拥有父类可访问的属性和方法。
# 重写/覆盖：在子类中定义与父类同名的方法，子类实例调用时优先使用子类版本。
# 注意：这通常是“子类自己的版本覆盖父类版本”，不是直接修改父类本身。
# 新增：子类可以定义父类没有的属性和方法。
# 属性覆盖要小心:不同语言规则不同。Java 中字段是“隐藏”不是多态重写;Python 中类属性可被同名覆盖，实例属性也可遮蔽父类属性。
# 子类通常可以用 super() / super 调用父类构造方法或方法。


class A:
    def __init__(self, a):
        self.name = a

    def foo(self, x):
        print(x + "," + "python")


class B(A):
    def __init__(self, a, b):  # 子类的构造函数,定义子类实例对象自己的属性.子类不写__init__(),就完全继承父类的__init__().
        super().__init__(a)  # 同时需要继承父类给对象的属性,也就是同时拥有自己和父类的对象属性.如果不需要就不用super().__init()
        self.age = b

    def foo2(self, y):
        # 实例对象的参数被传入父类的同名方法中.ok-->y-->x
        super().foo(y)
        print("添加新方法")


b = B("jack", 20)
print(b.name, b.age)
b.foo2("ok")
# 结论
# 情况	                                      是否自动继承父类 __init__	          是否需要 super().__init__()
# 子类没有 __init__	                          是，自动使用父类 __init__	          不需要
# 子类有 __init__，要初始化父类部分	          不会自动执行父类 __init__	          需要手动写
# 子类有 __init__，但不需要父类初始化	      不自动执行	                      可以不写，但父类属性不会初始化


# 父类
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def say(self):
        print("hello every one.")


# 子类一
class Teacher(Person):
    def __init__(self, name, age, level):  # 增加属于自己的属性level
        super().__init__(name, age)  # 继承父类的name,age属性
        self.level = level

    def teach(self):  # 增加自己的方法
        print("我在教学")


# 子类二
class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def listen(self):
        print("我在听课")


# 以上的先定义父类,派生子类的顺序也可以逆转:写了多个子类,发现有相同的属性和方法,就归纳到一个父类里面,以便维护.
