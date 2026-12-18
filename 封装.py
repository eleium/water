# 1,改变变量的作用域.
# 当多个函数需要对同一个变量进行操作的时候:调用,修改等


# n=10  #-->全局变量

# def foo1():
#     global n
#     print(n)


# def foo2():
#     global n
#     n+=1    #改变了全局变量n的值
#     print(n)


# foo1()
# foo2()
# print(n)

# 如何保持全局变量不变,而又能多种方式访问修改一个变量呢? 用类封装起来.

n = 55


class One:
    def __init__(self, n):  # 形参等待实例对象传参.名字随便,只是个占位.可以叫n ,也可以叫x,是位置参数.

        self.n = n  # 把传进来的值赋值给实例对象的n 属性.

    def foo1(self):
        # print(self.n)
        return self.n

    def foo2(self):
        self.n += 1
        # print(self.n)
        return self.n


s1 = One(10)
print(s1.foo2(), s1.foo1())
# -->11 11 这里特别注意调用的顺序:先调用foo2(),执行n+=1, n变成了11; 然后调用foo1(),n已经是11了.
# 这就是局部变量被更改: n的值被更改,意味着实例对象的n属性(self.n)值被更改了.

s2 = One(20)
print(s2.foo1(), s2.foo2())
# -->20  21  这个实例化对象,先调用foo1(),然后再调用foo2(),所以n 的值先是20,然后是21.

# 以上的例子,实例化对象传递进去的实参,也就是n,是统一的,但是可以被不同实例用不同的方法调用操作修改.(注意调用顺序.)
print(n)
# -->55
# ****这个n 是类外面的全局变量,没有被更改.类里面的n是局部变量,是实例对象的self.n属性,每个实例独自拥有,跟外面的n没有任何关系.


print("*" * 50)

# 私有属性:实例对象通过实例对象的方法,来修改或获取本身的私有属性值.对私有属性是一种保护.
# 其他的实例对象无法修改或获取.这也是封装的一个功能.


class Two:
    def __init__(self, x):
        self.__age = x
        # 此时,__age是实例对象的私有属性.不能通过print(t.__age)来打印,也不能t,__age=10来更改属性值.
        # 只能用下面的方法更改属性值和获取属性值:

    def set_age(self, new_value):
        # 通过条件,判断更改的数据是否合理(人的寿命1-120岁),来保护属性值.(不合理的,没法更改私有属性)
        # 果值不合理（比如传 200），它会返回原值，不报错。,不合法时不更改，返回原值。
        if 0 < new_value < 120:
            self.__age = new_value
        return self.__age

    def get_age(self):
        return self.__age


t = Two(30)  # 只有实例本身,能调用实例对象的类方法,来获取或更改这个实例的私有属性.其他的实例不能如此操作.

print(t._Two__age)
# 注：Python 私有属性是约定+改名机制，并非绝对不可访问，外部可通过 _类名__属性名 强行访问，但不应这样做。

print(t.get_age())  # -->30  通过get_age(self)方法来获取实例t的私有属性值.
print(t.set_age(40))  # -->40 通过set_age(self,new_value)的方法,来更改其私有属性值.
