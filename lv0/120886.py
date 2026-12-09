def solution(before, after):
    # 순서만 바꿔 만들 수 있다는 건 두 문자열을 정렬했을 때 같다는 뜻이다
    # 시간 복잡도: O(n log n), n은 before의 길이
    return 1 if sorted(before) == sorted(after) else 0
