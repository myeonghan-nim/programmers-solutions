# 앞에서부터 두 자리씩 끊어야 하므로 수가 아닌 문자열로 읽어 슬라이스한다
number = input()
print(sum(int(number[i : i + 2]) for i in range(0, len(number), 2)))
