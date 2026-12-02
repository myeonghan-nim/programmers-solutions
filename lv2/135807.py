from math import gcd


def solution(array_a, array_b):
    # 한쪽 카드를 모두 나누는 수는 그 카드들의 최대공약수의 약수뿐이다. 최대공약수가 상대 카드 중 하나를 나눈다면 그 약수들도 똑같이 나누므로, 최대공약수가 조건에 맞지 않으면 더 작은 약수도 맞지 않는다.
    # 그래서 양쪽의 최대공약수 두 개만 확인하면 된다.
    # 시간 복잡도: O(n log M) (n은 카드 수, M은 카드에 적힌 수의 최댓값)
    def largest_divisor(mine, others):
        divisor = gcd(*mine)
        return divisor if all(other % divisor for other in others) else 0

    return max(largest_divisor(array_a, array_b), largest_divisor(array_b, array_a))
