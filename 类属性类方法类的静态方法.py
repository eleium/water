# class attribute, class method, class


class Student2507:
    def __init__(self, name, teacher):
        self.name = name
        self.teacher = teacher

    def get_teacher(self):
        print(self.teacher)


student1 = Student2507("jack", "michel")
student2 = Student2507("peter", "michel")
student3 = Student2507("mike", "michel")

print(vars(student1), vars(student2), vars(student3))
# vars(obj) 是内置函数：返回对象 obj 的 __dict__ 属性，也就是一个字典，里面装着这个对象的所有实例属性名和对应的值。

print(student1)  # --><__main__.Student2507 object at .....>
# 因为student1里面没有定义__str__,(给用户看的),也没有定义__repr__(给开发者自己看的),所以就继续往前找:object.__repr__
print([student1])


# 如果student1定义了__str__,或者__repr__,情况就不同.这两个魔法方法,都是把实例对象转为字符串.
# 所以__str__和__repr__是啥?      是python的特殊的方法,也叫魔法方法(magic method).前后带两个下划线.
# _str__:给人看的,友好、可读。print(obj)、str(obj) 时调用。
# __repr__:给开发者/调试看的,精确、尽量能还原对象.repr(obj)\交互式命令行直接敲变量、打印列表/字典里的元素时调用.


"""`__str__` 和 `__repr__` 是 Python 类的两个**特殊方法（也叫魔术方法/双下划线方法）**,
专门用来规定：**这个类的对象被转成字符串时，到底长什么样**。

在你之前的例子中，`print(student1)` 输出 `<__main__.Student2507 object at 0x...>`,
就是因为没定义这两个方法,Python 只能使用默认的、看不懂的地址表示。定义了它们，就能自定义输出。

 一句话区分
- **`__str__`**：给**人**看的，友好、可读。`print(obj)`、`str(obj)` 时调用。
- **`__repr__`**：给**开发者/调试**看的，精确、尽量能还原对象。
`repr(obj)`、交互式命令行直接敲变量、打印列表/字典里的元素时调用。

 1. 它们是什么
它们是定义在类里面的普通方法，但名字被 Python 保留，会在特定时机自动触发：

class Student2507:
    def __init__(self, name, teacher):
        self.name = name
        self.teacher = teacher

    def __str__(self):
        return f"学生：{self.name}，老师：{self.teacher}"

    def __repr__(self):
        return f"Student2507(name={self.name!r}, teacher={self.teacher!r})"

注意：**它们必须返回字符串**,只能用return ,而不能 `print`。如果返回非字符串会报 `TypeError`。

 2. `__str__` 是什么

## 触发时机
s = Student2507('jack', 'michel')

print(s)        # 调用 __str__
str(s)          # 调用 __str__
f"学生是 {s}"    # 调用 __str__


输出：

学生:jack,老师:michel


 设计目的
- 面向最终用户；
- 注重**可读性**;
- 常用于日志展示、界面显示。

默认情况
如果不定义 `__str__`,`print(s)` 会退而调用 `__repr__`。


3. `__repr__` 是什么

 触发时机

s = Student2507('jack', 'michel')

repr(s)         # 调用 __repr__
[s]             # 列表里显示元素，调用 __repr__
{'a': s}        # 字典里显示值，调用 __repr__


在交互式 Python 环境(REPL)里直接敲变量名回车,也会调 `__repr__`:

>>> s
Student2507(name='jack', teacher='michel')


 设计目的
- 面向开发者；
- 注重**精确性、无歧义**;
- 理想情况下，`repr(s)` 返回的字符串，看起来就像能重新创建这个对象的 Python 代码：

Student2507(name='jack', teacher='michel')


如果执行 `eval(repr(s))`，理论上能还原一个相同对象（前提是类可用、参数能还原）。

默认情况
如果不定义 `__repr__`，会使用 `object.__repr__`，输出：
<__main__.Student2507 object at 0x7f3a9c2b1d30>
这正是你之前看到的那串。


 4. 两者同时定义 vs 只定义一个

| 定义情况                 | print(obj) / str(obj)| `repr(obj)` / 列表里          | 交互式直接敲对象 |

| 都不定义                 | `<__main__.类名 object at 0x...>`                         | 同左 | 同左 |
| 只定义 `__str__`         | 用 `__str__`          | 仍是 `<... object at 0x...>`      | 仍是 `<... object at ...>` |
| 只定义 `__repr__`        | 用 `__repr__`（回退） | 用 `__repr__`                     | 用 `__repr__` |
| 两个都定义               | 用 `__str__`          | 用 `__repr__`                     | 用 `__repr__` |

**重要规则：**
- `print()` 和 `str()` 优先找 `__str__`，找不到就回退到 `__repr__`;
- `repr()` 永远找 `__repr__`，找不到就回退到默认的 `object.__repr__`;
- 容器（列表、字典、元组）打印内部元素时，**一律用 `__repr__`**，不用 `__str__`。

所以实践建议：
> **至少定义 `__repr__`**，否则调试时看到一堆内存地址很痛苦。需要好看的人类展示时，再定义 `__str__`。


# 5. 具体对比示例
class Student2507:
    def __init__(self, name, teacher):
        self.name = name
        self.teacher = teacher

    def __str__(self):
        return f"学生 {self.name}，老师 {self.teacher}"

    def __repr__(self):
        return f"Student2507({self.name!r}, {self.teacher!r})"

s = Student2507('jack', 'michel')

print(s)
# 学生 jack,老师 michel        ← __str__

print(str(s))
# 学生 jack,老师 michel        ← __str__

print(repr(s))
# Student2507('jack', 'michel') ← __repr__

print([s])
# [Student2507('jack', 'michel')] ← 列表里用 __repr__

print(f"{s!r}")   # 强制用 repr
# Student2507('jack', 'michel')

print(f"{s}")     # 默认用 str
# 学生 jack,老师 michel


`!r` 是 f-string 里的格式化标记，表示对变量调用 `repr()`；默认是 `str()`。

# 6. 为什么 `__repr__` 里常看到 `!r`


return f"Student2507({self.name!r}, {self.teacher!r})"


`!r` 对字符串会加引号，便于区分：

- 不加 `!r`:`Student2507(jack, michel)` —— 看起来像变量名，不精确；
- 加 `!r`:`Student2507('jack', 'michel')` —— 明确是字符串值，更像可执行代码。

所以 `__repr__` 常用 `!r`，让输出无歧义。


# 7. 和 `vars()`、`dir()`、默认 `print` 的关系

s = Student2507('jack', 'michel')


- `print(s)` → 走 `str(s)` → 优先 `__str__`，没有则 `__repr__`，再没有就默认 `<__main__.Student2507 object at 0x...>`。
- `repr(s)` → 永远优先 `__repr__`，没有就默认内存地址。
- `vars(s)` → 不走 `__str__/__repr__`，直接返回实例属性字典 `{'name': ..., 'teacher': ...}`。
- `dir(s)` → 不走这两个，返回可用属性/方法名列表。

你之前用 `vars(student1)` 看到的是属性字典；而 `print(student1)` 看到的是对象默认表示。
定义 `__str__/__repr__` 后，`print(student1)` 就会变得有意义，但 `vars` 不受影响。


# 8. 一句话总结

> `__str__` 和 `__repr__` 是控制“对象如何转成字符串”的两个魔术方法:
`__str__` 负责给人看（`print` 默认用），`__repr__` 负责给开发者看（调试、列表显示、交互式环境用）。
都不写时 Python 只能打印 `<模块.类 object at 内存地址>`;
至少写 `__repr__` 是最佳实践，想要更好的展示再写 `__str__`。
"""

print("-------------------------------------------------------------------------------------")

# 因为每个学生的teacher属性都一样(班级里的教师是唯一的),所以把实例对象的这个属性提到类属性里面,节省资源:


class Student2507_1:
    teacher = "michel"  # 将teacher设置为类属性,而不是实例属性.每个实例自然获得该属性.

    def __init__(self, name):
        self.name = name

    @classmethod
    def get_teacher(cls):  # 类方法.形参cls代表类,cls.teacher就是类的teacher属性
        print(f"my teacher is {cls.teacher}.")

    @staticmethod  # 类的静态方法
    def foo():  # 静态方法,不需要对象,也不需要类
        print("hello python.")


s = Student2507_1("jack")
print(s.name)  # --->jack  对象自己的属性
print(s.teacher)  # --->michel  对象拥有类属性

s.teacher = "peter"
print(s.teacher)  # -->peter  对象更改自己的属性,不影响类的属性
print(Student2507_1.teacher)  # -->michel  类属性

Student2507_1.get_teacher()  # --->my teacher is michel    类方法
s.get_teacher()  # --->my teacher is michel 对象拥有类方法,
# 调用的是类方法,传进去的是类的属性,cls=Student2507_1,cls.teacher就是 student2507_1的michel属性.

# 以上说明,类的属性class attribute 和类的方法class method ,都是类的实例对象可以拥有的.
# 对象调用类方法和属性的时候,先查看对象本身有没有这个同名属性和方法,如果有,先调用自身的.如果没有,才去找类的同名属性和方法.

s.foo()  # -->hello python
Student2507_1.foo()  # -->hello python
# 对象和类都可以直接调用类的静态方法

"""
# 静态方法（`@staticmethod`）详解

先直接回答你的三个问题：

1. **作用**：把“逻辑上属于这个类、但既不需要访问实例属性、也不需要访问类属性”的函数，**归到这个类的命名空间里**，
实现代码组织和语义清晰。
2. **如何调用**:`类名.foo()` 或 `对象.foo()`。
3. **对象和类都能调用吗**:**能，而且两者完全等价**，都不会自动传入 `self` 或 `cls`。

## 1. 它到底是什么

class Student2507_1:
    @staticmethod
    def foo():
        print('hello python.')


本质上，`foo` 就是一个**普通函数**，只是被放在了类的内部，并用 `@staticmethod` 修饰，告诉 Python：

> 通过类或实例调用它时，不要自动塞入 `self` 或 `cls`。

它和模块顶层写的普通函数几乎一样：

def foo():
    print('hello python.')

区别只在于它挂在类的命名空间下，调用时写成 `Student2507_1.foo()`。


## 2. 如何调用：类和对象都可以

Student2507_1.foo()   # hello python.

s = Student2507_1('jack')
s.foo()               # hello python.


两种写法效果**完全一样**,`foo()` 收到的参数都只有它自己声明的参数，没有额外的 `self` 或 `cls`。

可以验证：
print(Student2507_1.foo)  # <function Student2507_1.foo at ...>
print(s.foo)              # <function Student2507_1.foo at ...>


通过实例拿到的也是同一个函数对象。

如果静态方法带参数，就正常传：
class Calc:
    @staticmethod
    def add(a, b):
        return a + b

print(Calc.add(1, 2))   # 3

c = Calc()
print(c.add(1, 2))      # 3

注意：调用 `Calc.add(1, 2)` 时，不会把 `Calc` 当成第一个参数塞进去；`c.add(1, 2)` 也不会把 `c` 塞进去。`a=1, b=2`。

## 3. 为什么需要它？设计作用

### 作用一：逻辑归属清晰，避免全局函数散落
比如学生类需要判断一个字符串是否符合学号格式：

class Student2507_1:
    @staticmethod
    def is_valid_id(sid):
        return sid.startswith('2507') and sid.isdigit()


这个功能**不需要某个学生对象的数据，也不需要类属性**，但它和“学生”这个概念强相关。
把它放进类里，比放在全局作用域更好找、更内聚：

print(Student2507_1.is_valid_id('2507123'))  # True


### 作用二：明确语义——不碰实例，也不碰类
看到 `@staticmethod`，读代码的人立刻知道：

- 它不依赖 `self.name` 这类实例状态；
- 也不依赖 `cls.teacher` 这类类状态；
- 它只是一个独立工具函数。

对比：

| 方法                            | 第一个参数 | 能访问实例属性 | 能访问类属性      | 典型用途 |

| 实例方法                        | `self`     | ✅             | ✅（通过类/实例） | 操作对象自身数据 |
| 类方法 `@classmethod`           | `cls`      | ❌             | ✅                | 操作类属性、工厂构造 |
| 静态方法 `@staticmethod`        | 无         | ❌             | ❌（需显式传入）  | 工具函数、校验、计算 |
 
### 作用三：统一由类管理，方便继承和调用
静态方法可以通过子类或实例调用，也方便统一从类命名空间访问：

class A:
    @staticmethod
    def helper():
        print('A helper')

class B(A):
    pass

B.helper()   # A helper


### 作用四：避免实例方法误用
如果写成普通方法：
class Student2507_1:
    def foo():
        print('hello')

那么：
Student2507_1.foo()   # 可以
s = Student2507_1('jack')
s.foo()               # TypeError: foo() takes 0 positional arguments but 1 was given


因为通过实例调用普通方法时,Python 会自动把 `s` 作为第一个参数传进去。
加上 `@staticmethod` 就不会自动传，`s.foo()` 和 `Student2507_1.foo()` 都正常。



## 4. 什么时候不该用静态方法

- 需要读/写实例属性 → 用实例方法 `self.xxx`
- 需要读/写类属性 → 用 `@classmethod` 的 `cls.xxx`
- 完全和类无关、也不体现类的概念 → 直接写模块级普通函数更简单

静态方法不是“更高级”，它只是用来**把无状态工具函数归到类里**。


## 5. 完整小例子

class Student2507_1:
    teacher = 'michel'

    def __init__(self, name):
        self.name = name

    @staticmethod
    def greet():
        print('hello python.')

    @staticmethod
    def is_adult(age):
        return age >= 18

    @classmethod
    def get_teacher(cls):
        print(f'my teacher is {cls.teacher}.')

    def introduce(self):
        print(f'my name is {self.name}.')

s = Student2507_1('jack')

Student2507_1.greet()       # hello python.
s.greet()                   # hello python.

print(Student2507_1.is_adult(20))  # True
print(s.is_adult(16))              # False

Student2507_1.get_teacher() # my teacher is michel.
s.introduce()               # my name is jack.

## 一句话总结

> `@staticmethod` 用于定义“不依赖实例、也不依赖类”的工具方法，
它既可以通过 `类名.foo()` 调用，也可以通过 `对象.foo()` 调用，二者完全等价；
主要价值是逻辑分组、语义明确、避免无意义的 `self/cls`，而不是用来访问对象或类的数据。
"""
