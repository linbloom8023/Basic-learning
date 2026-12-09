# 输入：三个电流值，单位mA
# 输出：一个表格，|电流值1(mA))|电流值2(mA)|电流值3(mA)|续航(h)|
# 边界: 电流值大于0；命令行参数少于4个
import sys

def runtime_hours(u:float, i:float, capacity_wh:float)->float:
    return capacity_wh/u/i

def print_table(I1:float, I2:float, I3:float)->None:
    header = [" ","I1(mA)", "I2(mA)", "I3(mA)"]
    Width = [10, 10, 10, 10]
    for cell, w in zip(header, Width):
        print(f"|{cell:<{w}}",end="")
    print("|")
    print("-"*(sum(Width)+len(Width)+1))

    if not (I1>0 and I2>0 and I3>0):
        print("电流应该全部大于0！请重新输入！")
        return None

    data_hours = ["hours:"]
    data_I = [I1, I2, I3]
    for I in data_I:
        hours = runtime_hours(24, I, 0.5*1000)
        data_hours.append(f"{hours:.2f}")
    for cell, w in zip(data_hours, Width):
        print(f"|{cell:<{w}}", end="")
    print("|")

if len(sys.argv)<4:
    print("用法：python3 battery.py [I1(mA)] [I2(mA)] [I3(mA)]")
    sys.exit(1)
I1 = float(sys.argv[1])
I2 = float(sys.argv[2])
I3 = float(sys.argv[3])
print_table(I1, I2, I3)
