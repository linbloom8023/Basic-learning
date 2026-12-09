# 输入：三个电流值，单位mA
# 输出：一个表格，|电流值1(mA))|电流值2(mA)|电流值3(mA)|续航(h)|
# 边界: 电流值大于0；命令行参数少于4个
import sys

def runtime_hours(u:float, i:float, capacity_wh:float):
    if i<=0:
        return None
    return capacity_wh/u/i

def print_table(I1:float, I2:float, I3:float):
    header = [" ","I1(mA)", "I2(mA)", "I3(mA)"]
    Width = [10, 10, 10, 10]
    for cell, w in zip(header, Width):
        print(f"|{cell:<{w}}",end="")
    print("|")
    print("-"*(sum(Width)+len(Width)+1))

    data_hours = ["hours:"]
    data_I = [I1, I2, I3]
    for I in data_I:
        hours = runtime_hours(24, I, 0.5*1000000)
        if hours is not None:
            data_hours.append(f"{hours:.2f}")
        else:
            print("电流值不能小于或等于0!请重新输入！")
            return 1
    for cell, w in zip(data_hours, Width):
        print(f"|{cell:<{w}}", end="")
    print("|")
    print()

if len(sys.argv)<4:
    print("用法：python3 battery.py [I1(mA)] [I2(mA)] [I3(mA)]")
    sys.exit(1)
I1 = float(sys.argv[1])
I2 = float(sys.argv[2])
I3 = float(sys.argv[3])
print_table(I1, I2, I3)

assert print_table(500, 1000, 2000) == None, "程序功能异常"
assert print_table(0, 100, 200) == 1, "程序判零逻辑异常"
assert print_table(-200, 100, 400) == 1, "程序判负值逻辑异常"
