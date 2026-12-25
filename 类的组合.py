# 类的组合与多态:
# 先定义两个类Gailun和类Ashe,这是两个游戏角色,可以看作类,实例化对象就是操作角色.


class Gailun:
    def q(self):
        print("盖伦-技能一")

    def w(self):
        print("盖伦-技能二")

    def e(self):
        print("盖伦-技能三")

    def r(self):
        print("盖伦-技能四")


# g=Gailun()#实例化对象,就是盖伦的一个角色


class Ashe:
    def q(self):
        print("艾希-技能一")

    def w(self):
        print("艾希-技能二")

    def e(self):
        print("艾希-技能三")

    def r(self):
        print("艾希-技能四")


# a=Ashe()#实例化对象,就是一个角色
# 游戏玩家也是一个类Player
class Player:
    def __init__(self, a):
        self.hero = a  # 玩家(实例对象)的属性是类Gailun是一个实例对象a. 参数a是形参,看实例化对象时传入的是g还是a.
        # 用hero,纯粹是为了表明这个属性名是一个角色,易读.完全可以是self.name=a,或者直接self.a=a

    def q(self):
        self.hero.q()  # 玩家的一个方法,对应Gailun的实例对象的一个同名方法

    def w(self):
        self.hero.w()

    def e(self):
        self.hero.e()

    def r(self):
        self.hero.r()


hero = Gailun()
# 给类Gailun实例化一个对象,名字叫hero,即是一个角色

p = Player(hero)
# 实例化一个对象,这个对象就是一个玩家.玩家有一个属性hero,这个属性就是前面两个类的对象g或a.
# 也就是说,一个类的实例对象,可以当作另外一个类的实例对象的属性.
#    p=Player(Gailun())
p.q()  # --->盖伦-技能一
# 玩家调用自己的q方法,实际操作的是组合的类Gailun的实例对象的q方法.

hero = Ashe()
# 如果改变称类Ashe的实例对象,则玩家调用方法就变成调用了类Ashed的实例对象的方法
p = Player(hero)
# p=Player(Ashe())
p.q()  # --->艾希-技能一


# 只是换了传入的参数,类的实例对象的方法就完全不同,这就是多态.


"""
结合你给出的代码，下面把 **类的组合(Composition)** 和 **多态(Polymorphism)** 做一次系统归纳。

 一、核心概念一句话

| 概念 | 一句话解释 | 你代码里的体现 |
|---|---|---|
| **组合** | 一个类把另一个类的**实例对象**作为自己的属性,形成“has-a(有一个)”关系 |
 `Player` 有属性 `self.hero`，而 `hero` 是 `Gailun` / `Ashe` 的实例 |
| **多态** | **同一个调用方式，换一个对象，就产生不同行为** 
| `p.q()` 在传入盖伦时打印“盖伦-技能一”，传入艾希时打印“艾希-技能一” |

组合解决的是**“对象之间怎么拼装”**；多态解决的是**“拼装后怎么灵活替换、统一调用”**。

# 二、组合：为什么用 `self.hero = a`?

1. 组合是什么
“组合”就是：**一个对象内部持有另一个对象**。
class Player:
    def __init__(self, a):
        self.hero = a

实例化后：
- `p` 是 `Player` 对象；
- `p.hero` 是 `Gailun`（或 `Ashe`）对象。

关系是：
Player 对象
 └── hero 属性 ──> Gailun/Ashe 实例对象


这叫 **has-a**:
> Player **有一个** hero。

2. 为什么这里不用继承？
如果不用组合而用继承，你可能会写成：
class GailunPlayer(Player): ...
class AshePlayer(Player): ...

问题：
- 每新增一个英雄，就可能多一个玩家子类，类爆炸；
- 玩家和英雄强绑定，游戏中途换英雄很麻烦；
- 继承表达的是“is-a(是一个)”，但“玩家是盖伦”逻辑并不对，应该“玩家操控盖伦”。

用组合后：
- 英雄类独立演进；
- 玩家类只管“操控英雄”；
- 运行时可以换：`p.hero = Ashe()`。

3. `hero` 这个名字必须吗？
**不必须。**


self.hero = a
self.a = a
self.champion = a

都合法。它只是属性名。叫 `hero` 是为了语义清晰。唯一要求是：`__init__` 里存的名字，和后面 `q/w/e/r` 里用的名字一致。

# 三、多态：换对象，行为就变
1. 你代码里的多态

p = Player(Gailun())
p.q()   # 盖伦-技能一

p = Player(Ashe())
p.q()   # 艾希-技能一

`Player.q()` 的代码没变：

def q(self):
    self.hero.q()

变化的是 `self.hero` 指向的对象。于是 `self.hero.q()` 分别执行了盖伦的 `q` 或艾希的 `q`。

**调用方写法统一，底层实现不同 —— 这就是多态。**

## 2. 多态的成立条件
这里能多态，靠的是：
1. **接口一致**:`Gailun` 和 `Ashe` 都有 `q/w/e/r` 方法；
2. **Player 只依赖接口，不依赖具体类**:`Player` 不写 `if isinstance(...)`，它只认“你有 `.q()` 就行”。

Python 是动态类型语言，这种多态属于 **鸭子类型(Duck Typing)**:

> 如果它走起来像鸭子、叫起来像鸭子，那它就是鸭子。  
> 只要传进来的对象有 `.q/.w/.e/.r`,`Player` 就能用。

## 3. 多态和组合的关系
组合提供了“容器”，多态提供了“容器里的东西可以换”。

class Player:
    def __init__(self, hero):
        self.hero = hero       # 组合：装进来
    def q(self):
        self.hero.q()          # 多态：按统一接口调用，具体行为由装进来的对象决定

# 四、为什么 Player 要再包一层 `q/w/e/r`?

你的写法：
def q(self):
    self.hero.q()

这相当于一个**转发（委托）层**。好处：

1. **统一玩家接口**：外部只调 `p.q()`，不用知道内部是 `p.hero.q()`。
2. **以后好加玩家逻辑**:
   def q(self):
       print("玩家按下 Q")
       if self.hero:
           self.hero.q()

   例如加冷却时间、蓝耗、计分、日志。
3. **隐藏内部结构**：将来英雄属性名从 `hero` 改成 `champion`，外部调用代码不用改。

当然，如果不需要这些，也可以直接 `p.hero.q()`，不定义 `Player.q`。但包装一层更符合“玩家作为操控者”的设计。
# 五、扩展：多态的其他实现方式

### 1. 鸭子类型（本例）
不要求继承，只要求方法名/签名一致。灵活，但错误在运行时才暴露。

### 2. 继承 + 方法重写

class Hero:
    def q(self): pass

class Gailun(Hero):
    def q(self): print("盖伦-技能一")

class Ashe(Hero):
    def q(self): print("艾希-技能一")
父类定义统一接口，子类各自实现。静态语言常用，也方便类型检查。

### 3. 抽象基类 / 接口约束(Python 中可选）
from abc import ABC, abstractmethod

class Hero(ABC):
    @abstractmethod
    def q(self): ...

强制子类实现 `q`，更规范。但它限制更强，不必要的时候不必上。

### 4. `typing.Protocol`（静态类型检查风格）

from typing import Protocol

class HeroProtocol(Protocol):
    def q(self): ...
    def w(self): ...

既保留鸭子类型的灵活，又让类型检查工具知道“传入对象应有哪些方法”。


# 六、组合 + 多态带来的设计好处
对应经典设计原则：

- **开闭原则(OCP)**：新增英雄 `Yasuo`，不用改 `Player` 代码，直接 `Player(Yasuo())`。
- **单一职责**：英雄类负责技能输出；玩家类负责玩家行为。
- **松耦合**:`Player` 不认识具体英雄类，只认识接口。
- **运行时灵活性**:`p.hero = Ashe()` 即可换英雄。

# 七、注意点 / 常见坑

1. **传入对象缺少方法会运行时报错**
   class Dog:
       pass

   p = Player(Dog())
   p.q()   # AttributeError: 'Dog' object has no attribute 'q'
   鸭子类型不会提前检查。可加 `hasattr`、`isinstance`、`Protocol` 或文档约定。

2. **方法名相同，语义要一致**
   如果某英雄的 `q` 不是技能而是“退出”，多态就失去意义。多态前提是**契约一致**。

3. **属性名不是契约的一部分**
   `Player` 内部叫 `self.hero` 只是实现细节；真正对外契约是 `.q/.w/.e/.r`。

4. **外部修改引用会影响玩家内部**
   g = Gailun()
   p = Player(g)
   # 如果修改 g 的某些属性,p.hero 指向同一个对象，也会跟着变

   这是引用语义，正常；如果需要隔离则拷贝或重新实例化。

5. **`Gailun` / `Ashe` 方法大量重复时**
   可以把共同接口提取到基类/抽象类/Protocol,减少重复声明。不过 Python 不一定必须继承，接口约定清楚也行。

# 八、最终总结模型
把整个过程压缩成一句话：

> **组合**让 `Player` 拥有一个 `hero` 对象；**多态**让 `Player` 只调用统一的 `self.hero.q()`,
而具体是盖伦还是艾希，由实例化时传入的对象决定。

结构图：

        Gailun.q/w/e/r          Ashe.q/w/e/r
              ▲                        ▲
              │                        │
        Gailun 实例             Ashe 实例
              ▲                        ▲
              │  作为参数传入           │
              └────── Player ──────────┘
                        │
                   self.hero
                        │
                   self.hero.q()
                 （同一接口，不同实现）

这就是 **组合 + 多态**：对象可插拔，调用方式统一，行为随对象变化。
"""
