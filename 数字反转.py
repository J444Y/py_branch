# 获取用户输入并转换为整数
num = int(input("请输入一个正整数："))
reverse_num = 0
temp = num  # 用临时变量保存原始数字，避免被修改

while temp > 0:
    # 1. 取出最后一位数字
    last_digit = temp % 10
    # 2. 拼接到反向数字中
    reverse_num = reverse_num * 10 + last_digit
    # 3. 去掉最后一位数字
    temp = temp // 10

print(f"{num} 反向打印的结果是：{reverse_num}")
