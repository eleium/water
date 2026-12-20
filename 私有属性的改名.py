class M:
    def __init__(self,x):
        self.__x = x
        
m = M(10)
m.__x = 20        #增加一个m的属性,并赋值20 因为原来的私有属性__x已经被改名_M__x,现在的__x只是一个普通的变量.
print(m.__x)      # -->20

print(m._M__x)    # -->10  私有属性__x已经被maglin改名,改成_类__属性名

m._M__x = 30      #更改私有属性的值
print(m._M__x)    #-->30

print(m)          #<__main__.M object at 0x7462647ae360>  是模块M的对象
print(vars(m))    #{'_M__x': 30, '__x': 20}  字典形式展现对象m的属性,有两个,一个是被修改过的私有属性:_M__x,另一个是刚被新建的属性m.__x
print(type(m))
print(dir(m))

print('---------------------')
print(m.__dict__)
print(m.__class__)