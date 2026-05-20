# 4、身体质量指数BMI的计算（BMI = 体重（kg）/ 身高（m）²）
# BMI计算+体型判断
weight = float(input("请输入体重（kg）："))
height = float(input("请输入身高（m）："))
bmi = weight / height ** 2
print(f"BMI数值：{bmi:.2f}")

if bmi < 18.5:
    print("体型偏瘦")
elif 18.5 <= bmi < 24:
    print("体型标准")
elif 24 <= bmi < 28:
    print("体型偏胖")
else:
    print("体型肥胖")