from math import comb


def solution(n):
    # 괄호 n쌍으로 만들 수 있는 올바른 문자열 수는 카탈란 수 C(2n, n) / (n + 1)이다.
    # 시간 복잡도: O(n)
    return comb(2 * n, n) // (n + 1)
