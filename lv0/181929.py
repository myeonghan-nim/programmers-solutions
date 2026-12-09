import math


def solution(num_list):
    # 곱이 합의 제곱보다 작을 때만 1이므로 두 값이 같으면 0이 된다
    # 시간 복잡도: O(n), n은 num_list의 길이
    return int(math.prod(num_list) < sum(num_list) ** 2)
