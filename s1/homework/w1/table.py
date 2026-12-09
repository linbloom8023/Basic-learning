# 输入：无
# 输出：数据表格|time(float/两位) |pos(float/两位) |vel(float/两位) |remarks(string))
# 边界：无
header = f"{"Time(s)":<10}{"Pos(m)":<10}{"Vel(m/s)":<10}{"Remarks":<12}"
print(header)
print("-"*len(header))

data = [(0.0, 1.2, 2.5, "起点"),
        (0.4, 1.5, 2.7, "时间点1"),
        (0.8, 2.4, 5.1, "时间点2"),
        (1.2, 3.0, 3.4, "时间点3")]
for time, pos, vel, remarks in data:
    print(f"{time:<10.2f}{pos:<10.2f}{vel:<10.2f}{remarks:<12}")
