def solution(beginning, target):
    # 같은 줄을 두 번 뒤집으면 원래대로이니 각 행·열은 뒤집거나 말거나 둘 중 하나다. 행 i, 열 j의 뒤집기 여부를 row[i], col[j]라 하면 diff[i][j] = row[i] ^ col[j]여야 한다.
    # row[0] = 0으로 두면 col과 나머지 row가 첫 행·첫 열에서 정해지고, 모든 행·열을 반대로 뒤집은 경우도 같은 결과라 그 횟수는 (n + m - flips)다.
    # 시간 복잡도: O(n * m)
    n, m = len(beginning), len(beginning[0])
    diff = [[b ^ t for b, t in zip(b_row, t_row)] for b_row, t_row in zip(beginning, target)]

    col = diff[0]
    row = [diff[i][0] ^ col[0] for i in range(n)]
    for i in range(n):
        for j in range(m):
            if row[i] ^ col[j] != diff[i][j]:
                return -1

    flips = sum(row) + sum(col)
    return min(flips, n + m - flips)
