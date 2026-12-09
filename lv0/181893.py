def solution(arr, query):
    # 짝수 번째 쿼리는 해당 인덱스까지만 남기고(뒷부분 버림), 홀수 번째 쿼리는 해당 인덱스부터만 남긴다(앞부분 버림). 매번 잘라 복사하지 않고 남은 구간의 경계만 옮긴다
    # 시간 복잡도: O(n + q), n은 arr의 길이, q는 query의 길이
    start, end = 0, len(arr)
    for i, q in enumerate(query):
        if i % 2 == 0:
            end = start + q + 1
        else:
            start += q
    return arr[start:end]
