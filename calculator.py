# 计算器v4.0：新增除法功能
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "除数不能为0"
    return a / b

# 测试
if __name__ == "__main__":
    print("加法结果：", add(5, 3))
    print("减法结果：", subtract(5, 3))
    print("乘法结果：", multiply(5, 3))
    print("除法结果：", divide(6, 2))