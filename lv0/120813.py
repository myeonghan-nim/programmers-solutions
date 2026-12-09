def solution(n):
    # n이 홀수일 때 n도 포함되도록 끝을 n + 1로 잡고, 1부터 2씩 건너뛰므로 결과가 이미 오름차순이다
    # 시간 복잡도: O(n)
    return list(range(1, n + 1, 2))
