def solution(n):
    # 문자열로 바꾸면 자릿수를 나눗셈 없이 한 글자씩 꺼낼 수 있다
    return sum(int(digit) for digit in str(n))
