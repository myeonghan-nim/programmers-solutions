import math


def solution(n):
    # 약수는 i와 n // i로 짝을 이루므로 제곱근까지만 나눠 보며 작은 쪽은 앞 목록에, 짝은 뒤 목록에 모은 뒤 뒤 목록을 뒤집어 이어 붙이면 오름차순이 된다
    # 시간 복잡도: O(√n)
    small, large = [], []
    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            small.append(i)
            if i != n // i:  # 제곱수의 제곱근은 짝이 자기 자신이라 한 번만 담는다
                large.append(n // i)
    return small + large[::-1]
