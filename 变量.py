
n=22
def foo():
    #声明:操作的是全局变量
    global n
    #修改了全局变量
    n=123
    print(n-20)
    return n
foo()#调用函数,最后return n ,把123传递到这里,存入了内存.但是没有print(),所以没有在终端显示.
print(foo()+1)#先调用函数,执行函数里面的print(n-20),把结果103输出到终端.最后return n又把123传递到print(foo()+1),变成print(123+1),终端输出124
print(n)

print('*****************')
m=80
def foo1(m):#形参也是局部变量.这里用了m,只是恰好与全局变量m重名了.
    m+=1
    return m
print(foo1(20))#-->21
print(foo1(80))#-->81 实参可以传入全局变量,但是到了函数内部,被当作局部变量使用
print(m)#-->80 
