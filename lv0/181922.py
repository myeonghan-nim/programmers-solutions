def solution(arr, queries):
    # 각 쿼리마다 구간 [s, e]를 돌며 k의 배수인 인덱스 위치의 값에 1을 더한다
    # 시간 복잡도: O(q * n), q는 queries의 길이, n은 arr의 길이
    for s, e, k in queries:
        for i in range(s, e + 1):
            if k and i % k == 0:  # k가 0일 수 있는데 0으로는 나눌 수 없으므로 건너뛴다
                arr[i] += 1
    return arr
