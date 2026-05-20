# 2、要求输入梯形的上底、下底、高，然后计算梯形的面积
# 用float支持小数输入，更贴合实际计算
up = float(input("请输入梯形的上底："))
down = float(input("请输入梯形的下底："))
height = float(input("请输入梯形的高："))

# 梯形面积公式：(上底+下底)×高÷2
print(f"梯形的面积area={(up+down)*height/2}")  #我自己写的

area = (up + down) * height / 2
# 格式化输出，排版更清晰
print(f"梯形的面积为：{area:.2f}") # 外面的 f：开启「变量插入功能」；里面的 f：控制「数字保留几位小数」