def solution(n):
    # 맨 오른쪽 덩어리의 너비로 나눠 센다. 너비 2인 덩어리는 3가지이고, 너비가 4 이상인 짝수일 때는 중간에 세로로 잘리지 않는 모양이 2가지씩 있어서 f(n) = 3 * f(n - 2) + 2 * (f(n - 4) + ... + f(0))이다.
    # 이 식에서 n 자리에 n - 2를 넣은 식을 빼면 f(n) = 4 * f(n - 2) - f(n - 4)로 줄어든다.
    # 시간 복잡도: O(n)
    if n % 2 == 1:
        return 0  # 칸 수 3 * n이 홀수라 2칸짜리 타일로는 채울 수 없다.

    previous, current = 1, 3
    for _ in range(n // 2 - 1):
        previous, current = current, (4 * current - previous) % 1_000_000_007
    return current
