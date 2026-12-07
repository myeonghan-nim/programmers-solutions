def solution(n, m, x, y, queries):
    # 도착점 (x, y)에서 쿼리를 거꾸로 되돌리며, 이곳에 도착할 수 있는 시작점 범위(직사각형)를 넓혀 간다. 벽에 붙은 쪽 경계는 벽에 막혀 멈춘 공들까지 포함하므로 그대로 두고, 반대쪽 경계만 dx만큼 민다.
    # 시간 복잡도: O(len(queries))
    top, bottom, left, right = x, x, y, y

    for command, dx in reversed(queries):
        if command == 0:  # 왼쪽으로 이동했으니 되돌릴 때는 오른쪽으로
            if left > 0:
                left += dx
            right = min(m - 1, right + dx)
        elif command == 1:
            if right < m - 1:
                right -= dx
            left = max(0, left - dx)
        elif command == 2:
            if top > 0:
                top += dx
            bottom = min(n - 1, bottom + dx)
        else:
            if bottom < n - 1:
                bottom -= dx
            top = max(0, top - dx)

        if left > m - 1 or right < 0 or top > n - 1 or bottom < 0:
            return 0

    return (bottom - top + 1) * (right - left + 1)
