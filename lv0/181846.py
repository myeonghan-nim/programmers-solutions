from itertools import zip_longest


def solution(a, b):
    # 일의 자리부터 한 자리씩 더하며 올림을 넘기는 세로셈이다. 10만 자리 수를 int로 바꾸면 변환이 선형보다 느리고 기본 변환 제한(4300자리)도 풀어야 한다
    # 시간 복잡도: O(n), n은 a와 b 중 긴 쪽의 길이
    digits = []
    carry = 0
    for x, y in zip_longest(reversed(a), reversed(b), fillvalue="0"):
        carry, digit = divmod(int(x) + int(y) + carry, 10)
        digits.append(str(digit))
    if carry:
        digits.append("1")
    return "".join(reversed(digits))
