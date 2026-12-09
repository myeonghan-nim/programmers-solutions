import heapq


def solution(num_list):
    # 가장 작은 5개만 필요하므로 전체를 정렬하지 않고 nsmallest로 오름차순 5개를 뽑는다
    # 시간 복잡도: O(n), n은 num_list의 길이
    return heapq.nsmallest(5, num_list)
