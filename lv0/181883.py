def solution(arr, queries):
    # 구간마다 원소를 하나씩 더하지 않고 차분 배열의 s에 +1, e + 1에 -1을 적은 뒤 누적합을 더한다
    # 시간 복잡도: O(n + q), n은 arr의 길이, q는 queries의 길이
    diff = [0] * (len(arr) + 1)
    for s, e in queries:
        diff[s] += 1
        diff[e + 1] -= 1
    added = 0
    for i in range(len(arr)):
        added += diff[i]
        arr[i] += added
    return arr
