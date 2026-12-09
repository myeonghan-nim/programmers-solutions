import sys

# 파이썬 정수 연산은 자릿수 제한이 없지만 문자열과 정수 사이 변환은 기본 4300자리로 막혀 있으므로 최대 10만 자리인 입력을 다루려면 제한을 풀어야 한다
sys.set_int_max_str_digits(0)


def solution(a, b):
    # 파이썬 정수는 자릿수 제한이 없어 두 수를 정수로 바꿔 그대로 더해도 넘치지 않는다
    # 시간 복잡도: O(n^2), n은 a와 b 중 긴 쪽의 길이 (CPython의 문자열과 정수 사이 변환이 자릿수의 제곱에 비례한다)
    return str(int(a) + int(b))
