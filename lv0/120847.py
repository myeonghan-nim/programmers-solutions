import heapq


def solution(numbers):
    # 원소가 모두 0 이상이므로 가장 큰 두 수를 곱한 값이 최댓값이다. 전체를 정렬하지 않고 큰 두 수만 뽑는다
    # 시간 복잡도: O(n), n은 numbers의 길이
    a, b = heapq.nlargest(2, numbers)
    return a * b
