class P:
    def __init__(self, name, age):
        # 创建私有属性
        self.__name = name
        self.__age = age

    @property
    # @property :属性装饰器.@property 是类上的属性访问器，实际操作的是实例数据；
    # 把原本是实例对象的方法,变成一个属性,这个属性能被实例调用访问:  p.name
    # 例子本身把要操作的对象,指向了私有属性 __name,和 __age.也可以是其他的属性.
    # def get_name(self):
    # 名字用name,表示对原私有属性__name操作,更直观:
    def name(self):
        return self.__name

    @property  # 把方法变成了类的属性,实例对象可以直接对这个属性操作,不同实例互不影响。
    # 它不是共享的普通“类属性”。(这个属性被指向了私有属性) :赋值/覆盖/删除/打印
    def age(self):
        return self.__age

    # @name.setter  # setter要对前面的name进行操作,所以前面必须是同名: name.setter
    # 这个方法定义的名字也应该跟property定义的一致,表示是对property定义的get_name的操作,并返回.
    # 如果名字不一致,就是返回了另外的名字
    @name.setter
    def name(self, new_name):
        # def get_name(self, new_name):
        self.__name = new_name
        return self.__name

    @age.deleter  # 对__age进行操作
    def age(self):
        del self.__age


p = P("jack", 30)

# p.set_name('peter')
# print(p.__name)#既然设置了私有属性,就不能直接访问.需要用方法get_name(self).
print(p.name)  # --->jack 赋值前的值

# print(p.get_name.setter('peter'))  # 因为property,已经把get_name变成了一个类的属性,要更改类属性值,直接赋值:
p.name = "peter"
print(p.name)  # --->peter 赋值后的值

del p.age
print(p.age)  # --->将报错:AttributeError: 没有这个属性.


"""总结:1,装饰器@property,首先把一个类方法,变成类一个类属性.这个属性包含的各种计算.操作被隐藏.
        2,后面如果有针对这个属性的操作,都需要把名字设置一致.
        3,后面的方法对其操作,就是当作对类的属性的操作.也就是平常说的 增删改查.
        4,操作本身的计算过程也被隐藏,调用者直接调用就行,不必关心是具体怎么操作的
        

一句话
        property 是类级别的，所有实例共用访问规则，但数据各自独立。
        只能作用于实例；访问 P.name 拿到的是 property 对象本身，不是实例值（除非你写类级魔法）。
        不是“方法变普通属性”，而是“访问方式像属性，底层仍调函数”。

        外部语法主要是读、写、删；
        内部逻辑可以远不止增删改查，还能做计算、校验、缓存、权限控制等。
        @property 不是限制你只能做四种操作，而是提供一个统一入口，把逻辑藏起来。"""


