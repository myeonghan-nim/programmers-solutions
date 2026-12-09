import heapq


def solution(numbers):
    # 음수가 있으므로 최댓값은 가장 큰 두 수의 곱 아니면 가장 작은 두 음수의 곱이다. 전체를 정렬하지 않고 양 끝의 두 수씩만 뽑아 비교한다
    # 시간 복잡도: O(n), n은 numbers의 길이
    a, b = heapq.nlargest(2, numbers)
    c, d = heapq.nsmallest(2, numbers)
    return max(a * b, c * d)
