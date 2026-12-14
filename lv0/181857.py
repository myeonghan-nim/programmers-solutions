def solution(arr):
    # 배열 길이보다 크거나 같아질 때까지 2를 거듭 곱해 목표 길이를 찾고, 모자란 만큼 뒤에 0을 붙인다
    # 시간 복잡도: O(n), n은 arr의 길이
    size = 1
    while size < len(arr):
        size *= 2
    return arr + [0] * (size - len(arr))
