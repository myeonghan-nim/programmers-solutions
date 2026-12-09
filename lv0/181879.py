import math


def solution(num_list):
    # 합과 곱을 가르는 기준은 원소 값이 아니라 리스트 길이다(11 이상이면 합, 10 이하면 곱)
    # 시간 복잡도: O(n), n은 num_list의 길이
    return sum(num_list) if len(num_list) >= 11 else math.prod(num_list)
