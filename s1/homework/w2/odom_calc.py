# 输入：初速度v0(m/s)、加速度a(m/s^2)、时间t(s)
# 输出：位移s = v0*t + a*t^2/2，单位m
# 边界：时间必须大于0

import sys
import math

v0 = float(sys.argv[1])
a = float(sys.argv[2])
t = float(sys.argv[3])

def calc_s(v0:float, a:float, t:float)->float:
    if len(sys.argv) < 4:
        print("用法：python3 odom_calc.py [vel] [acc] [time]")
        sys.exit(1)
    if t < 0 or math.isclose(t,0):
        raise ValueError(f"时间：{t} > 0")
    return v0*t + a*t**2

assert math.isclose(calc_s(1.0, 2.0, 2.0),10), "逻辑功能异常"

print(f"位移：{calc_s(v0, a, t):.2f} m")
