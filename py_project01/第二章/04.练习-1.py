#   1、计算输入的三个整数的平均数

# 错误一：
# x, y, z = int(input("请输入三个整数："))
# ave = (x + y + z) / 3
# print(ave)
# 运行：
# 请输入三个整数：10
# 报错：TypeError: cannot unpack non-iterable int object
# 意思：不能把一个整数，拆分成 x、y、z 三个变量。

# 错误二：
# x, y, z = input("请输入三个整数：")
# x = int(x)
# y = int(y)
# z = int(z)
# ave = (x + y + z) / 3
# print(ave)
# 运行：
# 请输入三个整数：10
# 报错：ValueError: not enough values to unpack (expected 3, got 2)
# 10 → 会被拆成 '1' 和 '0'（只有 2 个字符）
# 但你要分给 x, y, z 3 个变量 → 不够分 → 报错！

# 方法一：
x = int(input("请输入第一个数："))
y = int(input("请输入第二个数："))
z = int(input("请输入第三个数："))
ave = (x + y + z) / 3
print(ave)  # 20.0

# 方法二：
# 下面这行是固定写法，记住它！
x,y,z = map(int,input("请输入三个整数，用空格隔开：").split())
ave = (x+y+z)/3
print(ave)  # 60.0
# map(int, 列表)
# 作用：把里面所有字符串变成整数
# 请输入三个整数，用空格隔开：50 60 70     # 默认按空格、多个空格、Tab分割，非常方便
# int 是类型，意思是转成整数
# map(float, 列表) → 转小数
# map(bool, 列表) → 转布尔值
# map(str, 列表) → 全部转字符串
