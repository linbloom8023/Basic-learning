# w2
- [odo.py]作为包导入时，会运行断言命令
> 根因：没有把assert命令写到__name__ == "__main__"下面
> 补丁：修改assert命令到__name__=="__main__"下
- [battery.py]打印表头发生SyntaxError。
> 根因: f-string里面{}的'" "<{w}'，使用空格占位，不需要'" "'
> 补丁：删除{}中的'" "'
- [odom_calc.py]参数检查落后于命令行解析
> 根因：参数检查应位于命令行解析之前，避免造成数组越界错误
> 验证：
$ odom_calc.py 
IndexError: list index out of range
> 补丁：把命令行参数检查放到命令行解析之前
- [odo.py]剪切函数clamp的实现 容差使用错误
> 根因：容差的有限值决定了剪切函数对上下限逼近的精度，例：容差为1e-9，但是x为-1e-10，下限规定是0，那么此时就会输出超限，输出为-1e-9
> 验证：
>>> clamp(-1e-10, 0, 3)
-1e-10          ← 返回了区间外的值！
> 补丁：调用库函数max(lo, min(hi, x))直接实现
- [odo.py]剪切函数clamp的边界规定错误 hi和lo可以相等
> 根因：误认为不可以相同，导致逻辑出错
> 验证：
>>> clamp(1, 2, 2)
ValueError      ← lo==hi 是合法区间（宽度 0），不该拒绝
> 补丁：同上
- [odo.py]ticks_to_meters函数 会发生除零错误
> 根因：ticks_per_rev做除数，再判定边界的时候，只判定了ticks_per_rev<0，而没有判定等于0的可能
> 验证：
>>>ticks_to_meters(2048, 0, 0.5)
ZeroDivisionError
> 补丁：判定<=0

