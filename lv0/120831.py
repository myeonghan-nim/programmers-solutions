def solution(n):
    # n이 짝수일 때 n도 더해지도록 range의 끝을 n + 1로 잡는다
    # 시간 복잡도: O(n)
    return sum(range(2, n + 1, 2))
