# 计算器v3.0：支持加、减、乘法（有bug）
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a + b  # 错误：应该是a*b，写成了加法

# 测试
if __name__ == "__main__":
    print("加法结果：", add(5, 3))
    print("减法结果：", subtract(5, 3))
    print("乘法结果：", multiply(5, 3))  # 这里会输出8，而不是正确的15