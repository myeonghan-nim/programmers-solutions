def solution(n):
    # 맨 오른쪽을 세로 타일 1개로 끝내면 남는 너비가 n - 1이고, 가로 타일 2개를 위아래로 쌓아 끝내면 n - 2라서 방법의 수는 f(n) = f(n - 1) + f(n - 2)인 피보나치 수열이 된다.
    # 시간 복잡도: O(n)
    previous, current = 1, 1
    for _ in range(n - 1):
        previous, current = current, (previous + current) % 1_000_000_007
    return current
