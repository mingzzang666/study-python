def add(a, b):
    return a+b

print(add(1, 2))

# **	    3 ** 5	제곱
# //	    3 // 5	몫
# %	    3 % 5	나머지
def calc(num1, num2):
    return num1//num2,num1%num2

result = calc(3, 10)
print(result)