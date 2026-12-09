def solution(numbers, n):
    # 앞에서부터 차례로 더하다가 합이 n보다 커지는 순간 그 합을 돌려준다
    # 시간 복잡도: O(n), n은 numbers의 길이
    total = 0
    for x in numbers:
        total += x
        if total > n:
            return total
