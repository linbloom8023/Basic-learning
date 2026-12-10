#输入：n
#输出：
"""
n      left_err    ratio    trap_err    ratio
10     ...
100    ...
1000   ...
"""
#边界：无

import math

def left_rect(n:int)->float:
    """左矩形计算积分integral_0^1(e^xdx)"""
    h = 1/n
    integral_exp = sum([math.exp(i/n) for i in range(n)]) * h
    return integral_exp

def trap_integral(n:int)->float:
    """梯形积分：输入n作为精度"""
    h = 1/n
    integral_exp = sum([((math.exp(i/n)+math.exp((i+1)/n))) for i in range(n)]) * h/2
    return integral_exp

def print_oneline(data, width):
    """按照表格形式打印一行数据或表头，输入一个数据列表以及表示单元格长度的列表"""
    for item, w in zip(data, width):
        if type(item) == str:
            print(f"{item:<{w}}", end="")
        elif type(item) == float:
            print(f"{item:<{w}.6f}", end="")
        elif type(item) == int:
            print(f"{item:<{w}}", end="")
    print("\n")

def error_calc(type:str, n:int):
    """
    根据积分的计算方法以及划分度n，输出误差
    """
    if type == "left":
        return abs(left_rect(n) - math.exp(1) + 1)
    elif type == "trap":
        return abs(trap_integral(n) - math.exp(1) + 1)
    else:
        return f"暂不支持计算{type}方法的误差"

if __name__ == "__main__":
    header = ['n', "left_err", "ratio", "trap_err", "ratio"]
    width = [7, 15, 10, 15, 10]
    n_list = [10,100, 1000]
    data = []
    for n in n_list:
        data.append([n, error_calc("left", n), error_calc("trap", n)])
        if n == 10:
            data[0].insert(2, "-")
            data[0].append("-")
        else:
            i = n_list.index(n)
            data[i].insert(2, data[i-1][1]/data[i][1])
            data[i].append(data[i-1][-2]/data[i][-1])
    print_oneline(header, width)
    for data_line in data:
        print_oneline(data_line, width)
    