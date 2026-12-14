from math import isqrt


def solution(n):
    # n % x == 1 이려면 x는 n-1을 나누어 떨어뜨려야 한다(단 x는 2 이상). 따라서 답은 n-1의 2 이상인 가장 작은 약수(= 가장 작은 소인수)
    # 시간 복잡도: O(√n)
    target = n - 1
    for x in range(2, isqrt(target) + 1):
        if target % x == 0:
            return x
    return target  # 제곱근까지 약수가 없으면 n-1은 소수이므로 n-1 자신이 답
