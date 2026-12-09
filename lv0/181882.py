def solution(arr):
    # 50 이상 홀수와 50 미만 짝수는 어느 조건에도 들지 않아 그대로 남는다
    # 시간 복잡도: O(n), n은 arr의 길이
    return [a // 2 if a >= 50 and a % 2 == 0 else a * 2 if a < 50 and a % 2 else a for a in arr]
