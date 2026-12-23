# 类的继承与重写1:
# 父类
class A:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def foo(self, x):
        pass

    def foo1(self, y):
        pass


# 子类继承父类的语法:class 子类(父类):
class B(A):
    # 重写父类的方法:本例给方法foo()添加了一个打印语句.
    def foo(self):
        print(f"我是{self.name}.")


b = B("jack", 18)
print(b.foo())  # 一般原则：函数里自己 print 就不要再套 print(函数())；要么让它 return，由外面决定怎么处理。
# b.foo()已经会有运行结果了.但是原方法没有返回值,再print就会多打印一个None出来.



print('----------------------------------------')

# 类的继承与重写二,super():
class C:
    #类C的属性name,是全局性的
    name='jack'
    def __init__(self, x):
        self.x = x

    def foo2(self, x):
        if x == 1:
            print("密码错误")
        elif x == 2:
            print("账号错误")
        else:
            print("未知错误")


class D(C):
    def __init__(self, y):
        self.y=y
        y=self.y+1

    #更改父类的一个方法.本例是更改了父类原方法的判断条件
    def foo2(self, y):

        if y == 3:
            print("验证码错误")

        else:
            # 用super(),调用父类的方法,并把参数传给父类的这个同名的方法
            super().foo2(y)


d = D(5)#实例化的时候传入参数,是因为定义类的时候,类的构造函数__init__(self,y)有一个y参数,所以必须d=D(5),
        #如果__init__(self),构造函数没有self之外的函数,实例化的时候就不能加参数:d=D().
d.foo2(2)
print(d.y)
print(d.name)#-->子类的实例,继承了父类的属性
d.name='peter'
print(d.name,C.name)#--->peter jack 子类只是更改了自己继承过来的属性,但是不能更改父类的属性

# class 子类(父类),子类可以重写父类的方法.(别人写的类,自己拿过来使用),
# 也可以写一个自己的方法+super().父类方法() ,方法名字一定要一致.才叫重写
# 如果子类没有自己的__init__()初始化,就会去找父类的__init__().此时要注意实例化对象时后的参数,个数要符合父类的要求.
