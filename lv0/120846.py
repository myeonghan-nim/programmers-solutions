import math


def solution(n):
    # 에라토스테네스의 체로 n 이하의 소수를 걸러 내면, 2부터 n까지의 수 중 소수가 아닌 수가 합성수다
    # 시간 복잡도: O(n log log n)
    is_prime = [False, False] + [True] * (n - 1)
    for i in range(2, math.isqrt(n) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = [False] * len(range(i * i, n + 1, i))
    return n - 1 - sum(is_prime)
