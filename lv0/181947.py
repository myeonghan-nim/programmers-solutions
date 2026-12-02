# 합은 수로 계산해야 하므로 입력을 정수로 바꾸고, 출력 모양은 f-문자열로 맞춘다
a, b = map(int, input().split())
print(f"{a} + {b} = {a + b}")
