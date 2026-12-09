# w2
- [odo.py]作为包导入时，会运行断言命令
> 根因：没有把assert命令写到__name__ == "__main__"下面
> 补丁：修改assert命令到__name__=="__main__"下
- [battery.py]打印表头发生SyntaxError。
> 根因: f-string里面{}的'" "<{w}'，使用空格占位，不需要'" "'
> 补丁：删除{}中的'" "'
