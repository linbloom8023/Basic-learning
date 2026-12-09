# 输入：无
# 输出：无
# 边界：无
import math

def speed(rpm:float, radius_m:float)->float:
    """轮速m/s->线速度m/s，v = 2*pi*r*rpm/60"""
    if radius_m <= 0:
        raise ValueError("轮子半径应大于0")
    return 2*math.pi*radius_m*rpm/60

def clamp(x:float, lo:float, hi:float)->float:
    """夹到区间内"""
    if lo >= hi - 1e-9:
        raise ValueError(f"lo:{lo} < hi:{hi}!")
    if x <= lo - 1e-9:
        return lo
    if x >= hi - 1e-9:
        return hi
    return x

def ticks_to_meters(ticks:int, ticks_per_rev:int, radius_m:float)->float:
    '''
    编码器计数 -> 位移
    x = ticks/ticks_per_rev*2*pi*r
    '''
    if ticks < 0 or ticks_per_rev < 0 or radius_m < 0:
        raise ValueError("转速、每周转速、半径，不能小于0!")
    return ticks*2*math.pi*radius_m/ticks_per_rev

def grade(score:float)->str:
    if score < 0 or score > 100:
        return "invalid"
    elif score >= (90 - 1e-9):
        return "A"
    elif (80 - 1e-9) <= score < (90 - 1e-9):
        return "B"
    elif (70 - 1e-9) <= score < (80 - 1e-9):
        return "C"
    elif (60 - 1e-9) <= score < (70 - 1e-9):
        return "D"
    else:
        return "F"

if __name__ == "__main__":
    assert abs(speed(100, 0.05) - 0.5236) <= 1e-4, "speed函数无法正确计算线速度"
    assert math.isclose(clamp(-5,0,3),0), "无法夹到下限"
    assert math.isclose(clamp(10,0,5), 5), "无法夹到上限"
    assert math.isclose(clamp(2,0,5), 2), "处于区间内不能正常输出原值"
    assert abs(ticks_to_meters(2048, 2048, 0.05) - 0.3142) < 1e-4, "ticks_to_meters函数无法正确计算转速"
    assert grade(54) == "F", "逻辑判定'F'有问题"
    assert grade(65) == "D", "逻辑判定'D'有问题"
    assert grade(78) == "C", "逻辑判定'C'有问题"
    assert grade(83) == "B", "逻辑判定'B'有问题"
    assert grade(97) == "A", "逻辑判定'A'有问题"
    assert grade(102) == "invalid", "上限100的逻辑判定错误"
    assert grade(-249) == "invalid", "下限0的逻辑判定错误"
