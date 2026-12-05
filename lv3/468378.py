def solution(depth, money, excavate):
    # worst[left][right]는 보물이 left열부터 right열 사이에 있을 때 운과 상관없이 찾아내는 데 드는 최소 비용이다. 어느 열을 먼저 파든 그 열의 비용에 왼쪽 구간과 오른쪽 구간 중 더 비싼 쪽을 더한 만큼은 각오해야 하므로, 그 값이 가장 작은 열을 먼저 판다.
    # 시간 복잡도: O(w^3)
    w = len(depth)
    # 빈 구간(left > right)의 비용 0을 worst[left][left - 1]과 worst[right + 1][right]로 바로 읽을 수 있게 한 칸씩 여유를 둔다.
    worst = [[0] * (w + 1) for _ in range(w + 1)]
    first = [[0] * w for _ in range(w)]
    for length in range(1, w + 1):
        for left in range(w - length + 1):
            right = left + length - 1
            worst[left][right], first[left][right] = min((depth[col] + max(worst[left][col - 1], worst[col + 1][right]), col) for col in range(left, right + 1))

    left, right = 0, w - 1
    while True:
        col = first[left][right]
        direction = excavate(col + 1)
        if direction == 0:
            return col + 1
        if direction < 0:
            right = col - 1
        else:
            left = col + 1
