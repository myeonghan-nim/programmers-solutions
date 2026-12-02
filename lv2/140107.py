from math import isqrt


def solution(k, d):
    # x좌표를 하나 정하면 찍을 수 있는 y의 최댓값이 sqrt(d^2 - x^2)로 정해지고, 0부터 그 값까지 있는 k의 배수의 개수가 그 x에서 찍는 점의 수다. 점을 하나씩 확인하지 않고 x마다 개수만 더한다.
    # 시간 복잡도: O(d / k)
    # d^2이 1조까지 커지면 실수 제곱근은 오차로 경계 위의 점을 잘못 셀 수 있어서 정수 제곱근(isqrt)을 쓴다
    return sum(isqrt(d * d - x * x) // k + 1 for x in range(0, d + 1, k))
