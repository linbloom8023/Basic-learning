# 自检
1. 
python3 a.py ——用于执行python代码文件，文件输出到终端
python3 -c "print(1)" ——用来直接写代码，-c参数的值就是代码，代码输出到终端
2. 
echo $? ——用来查看上一条命令的返回值
S? ——是Shell的特殊环境变量，用来保存上一条命令的返回值
如果输出为0，一般表示上一条命令运行成功，如果是1或者其他值，那么表示命令执行失败或者异常。
3. 
> ——重定向符号，把标准输出写入文件，覆写
>> ——重定向符号，把标准输出追加写入文件，追加
4.
我的程序运行在我的“/storage/emulated/0/Code_Projects/Python_Projects/Basic_learning/"下
因为我是用的安卓机，装上了termux，使用nvim来编写程序，目前已经学习B站上的:Linux最小入门学习。能够自行实现一些linux的使用以及nvim的编程。
我的程序读的是这个目录下的文件，现在我已经按照W01写了erros.md、hello.py、units.py、.gitignore、 README.md文件，这个仓库也被git初始化了，存在.git文件夹。
现在打算的目录结构是这样的，在"Basic_learning/"下保留"README.md"、".gitignore"文件,其他删除。再创建目录：sX/，用来存放每一阶段的作业和代码文件(第一阶段命名为s1，以此类推)。
在sX下创建一个目录：homework/wX，里面创建文件：notes.md，表示某一周的作业。
在sX下创建目录：course/wX，里面放我讲义上要求复现或者学习的代码文件。
在sX下创建目录：test/wX，里面放测试卷里要写的代码以及.md文件。

erros.md文件放在sX/wX下用于统计一周的错误。
notes.md作业里包含讲义自检和作业卷的回答。
5. 
sys.argv[0]是第一个命令行参数，在"python3 units.py 36"中，sys.argv[0]是第一个参数："units.py"，sys.argv[0]是第二个命令行参数："36"。

# A组
A1-3 
——第一个字符代表文件类型，'d'是目录，'-'是普通文件；
——第四个字符是该文件用户的读权限，'r'是可读，'-'是不可读
A1-4
——输出为7，因为sys.exit(7)的执行结果就是程序以代码7退出，文件输出为7，而echo $?是打印上一条命令的输出，因而输出为7
A1-5
——cat hello.py

