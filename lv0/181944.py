# print에 값을 쉼표로 나눠 넘기면 사이에 공백이 하나 들어가 "n is even" 꼴이 된다
n = int(input())
print(n, "is even" if n % 2 == 0 else "is odd")
