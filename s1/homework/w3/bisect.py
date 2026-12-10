#输入：无
#输出：输出迭代次数与结果
#边界：无

def bisect_iter():
    """二分法求√2，返回迭代次数和结果，精度1e-12"""
    lo, hi = 0.0, 2.0
    tol = 1e-12
    count = 0
    mid = (lo + hi)/2
    while (abs(mid**2 - 2)) > tol:
        if mid**2 > 2:
            hi = mid
        elif mid**2 < 2:
            lo = mid
        mid = (lo + hi)/2
        count += 1
    return count, mid

if __name__ == "__main__":
    count, value = bisect_iter()
    print(f"迭代次数：{count}；结果：{value}")