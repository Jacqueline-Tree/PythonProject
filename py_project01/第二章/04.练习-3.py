# 3.要求输入圆的半径，然后计算圆的周长和面积（周长：2πr，面积：πr²）
# 初步写的：
r = float(input("请输入圆的半径："))
π = 3.14
perimeter = 2*π*r
area = π*r*r
print(f"圆的周长：{perimeter}；圆的面积：{area}")

# 修正得更好：
# 输入半径，计算圆周长和面积
r = float(input("请输入圆的半径："))
PI = 3.14   # π 改成 PI，Python 规范常量全大写
circumference = 2 * PI * r  # perimeter → circumference（周长标准英文）
area = PI * r ** 2  # r*r 改成 r**2，Python 专用平方写法更专业
print(f"圆的周长：{circumference:.2f}")  # 保留 2 位小数  :.2f 自动四舍五入，结果干净好看
print(f"圆的面积：{area:.2f}")

# 进阶版（用系统精准 π 值，更准确）
import math
r = float(input("请输入圆的半径："))
c = 2 * math.pi * r
s = math.pi * r **2
print(f"周长={c:.2f}，面积={s:.2f}")

# 一句话总结差别
# 第一种：π=3.14 + 不四舍五入
# 第二种：π=3.14 + 四舍五入保留 2 位
# 第三种：π= 高精度（3.1415926...）+ 四舍五入保留 2 位
# 推荐以后应该用：进阶版（第三种）