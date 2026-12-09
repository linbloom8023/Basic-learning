#输入：无
#输出：无
#边界：无

print("用0.1累加10次")
num = 0.1
sum = 0
for i in range(10):
    sum += num
mul_result = num*10

print(f"累加结果：1.0 - sum = {1.0 - sum}")
print(f"累乘结果：1.0 - mul_result = {1.0 - mul_result}")
print("可见结果存在差异")
print("差异的来源是浮点数精度误差导致的，累加之后会把误差也累加进来，造成误差累积的问题")
print("因此对于浮点数的计算，能用乘法就不用加法，减小误差累计")
