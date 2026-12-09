# 讲义作业
1. 
int("3.9") -> ValueError 
int(3.9) -> 3

2.
因为存在浮点数误差，正确判别式：math.isclose(0.1+0.2, 0.3)

3. 
x>0 -> "正"
x<0 -> None

4. 
clamp(5, 0, 3) -> 3
clamp(-5, 0, 3) -> 0

5. 
7 // -2 -> -4
7 % -2 -> -1

6. 

# A组作业
1. 预测题
- 0.3
- False
- -4 -1
- 3 4 2
- False False False False
- 0.333
- 2
- 'b' 'c'
- True
- 2.5 2 2
2. 
- a=0.0, b=0.0 -> abs(a-b)<1e-9 -> True
- 因为存在浮点数误差，不能直接判等
3. 
- input()返回键盘输入（字符串类型），所以x是str类型，无法直接和int型数据相加，会抛出ValueError
- (1) print(x + 1) -> print(float(x) + 1)
- (2) x = input("x: ") -> x = float(input("x: "))
4. 
和自检作业的第三题相同

# B组作业
- B2-3
return返回的值可以被=捕捉，而print的值输出到终端。
因为要用assert来调试函数，需要捕捉函数输出
