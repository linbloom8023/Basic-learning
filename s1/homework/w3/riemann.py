#输入：n
#输出：三行输出，第一行打印n，第二行打印近似值，第三行打印绝对误差
#边界：无

import sys
import math

def left_rect(n:int)->float:
    """左矩形计算积分integral_0^1(e^xdx)"""
    h = 1/n
    integral_exp = sum([math.exp(i/n) for i in range(n)]) * h
    return integral_exp

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"用法：python riemann.py [n]")
        sys.exit(1) 
    n = int(sys.argv[1])
    print(f"{n}")
    print(f"近似值：{left_rect(n)}")
    print(f"绝对误差：{abs(math.exp(1) - left_rect(n)) - 1}")
    print(f"真实值：{math.exp(1)-1}")