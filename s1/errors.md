# W1
1. 
- 报错原文：
Traceback (most recent call last):
  File "/storage/emulated/0/Code_Projects/Python_Projects/Basic_learning/s1/w1/homework/units.py", line 7, in <module>
    print(f"speed: {sys.argv[1] / 3.6:.2f} m/s")
                    ~~~~~~~~~~~~^~~~~
TypeError: unsupported operand type(s) for /: 'str' and 'float'Traceback (most recent call last):
  File "/storage/emulated/0/Code_Projects/Python_Projects/Basic_learning/s1/w1/homework/units.py", line 7, in <module>
    print(f"speed: {sys.argv[1] / 3.6:.2f} m/s")
                    ~~~~~~~~~~~~^~~~~
TypeError: unsupported operand type(s) for /: 'str' and 'float'
- 假设：
sys.argc是一个字符串列表，里面的数据类型是字符串，无法对其进行数值运算
- 验证：
在报错的上一行加上打印代码：
print(type(sys.argv[1]))
运行一下，看看是不是<class 'str'>
- 真因：
验证发现sys.argv[1]的类型就是字符串，不能直接参与数值运算
2. 
- 报错原文：
Traceback (most recent call last):
  File "/storage/emulated/0/Code_Projects/Python_Projects/Basic_learning/s1/w1/homework/table.py", line 1, in <module>
    header = f"{"Time:<8"}{"Pos(m)":<10}{"Vel(m/s)":<10>}{"Remarks":<12}"
                                        ^^^^^^^^^^^^^^^^^
ValueError: Unknown format code '>' for object of type 'str'
- 假设：
我敲'<'键时，会自动帮我补全配对的'>'，我没有发现，导致把语法搞错
- 验证：
删除右边的'>'，查看是否可以正确运行
- 真因：
我的'<'会帮我自动补齐右边的'>'，这是错误的
The key '>' will auto complete the missing key '>'. And I didn't find the issue.
3. 
- 报错原文
$ python units.py 24.3
speed: 6 m/s
- 假设：
理应是6.75m/s，而这里变成了6，小数位被截断，很可能是程序在接收命令行参数传入的24.3时被处理成了int类型，导致发生了截断
- 验证
在接受命令行参数的下一行添加类型打印：print(tpye(speed))
注释掉剩余部分，看输出是否为<class 'int'>
- 真因
错误原文：int(sys.argv[1])，把参数转换为了int类型，使得小数位被截断。
4. 
- 目标逻辑：
程序w1/homework/table.py应该可以输出表头，并且在表头下面输出一行'-'
- 实际表现：
程序输出了正确表头，但是下一行输出的'-'个数和上一行表头的字符数不匹配，少了一个
- 差异分析：
使用print('-'*43)打印'-'的个数不对，因此这里可以使用len(header)来匹配表头长度，这样就可以避免修改了表头长度而导致的'-'长度不匹配的问题
- 验证：
把原程序的print('-'*43)改为print('-'*len(header))
- 真因：
少数了一个表头长度，应该是44，已修改-> "'-'*len(header)"
