def solution(arr, queries):
    # 조건에 맞는 값이 없으면 min이 예외를 내므로 default=-1로 "없으면 -1"을 함께 처리한다
    # 시간 복잡도: O(q * n), q는 queries의 길이, n은 arr의 길이
    return [min((num for num in arr[s : e + 1] if num > k), default=-1) for s, e, k in queries]
