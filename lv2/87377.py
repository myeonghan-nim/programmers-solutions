from itertools import combinations


def solution(lines):
    # 두 직선 A1x + B1y + C1 = 0, A2x + B2y + C2 = 0의 교점은 x = (B1C2 - B2C1) / (A1B2 - A2B1), y = (A2C1 - A1C2) / (A1B2 - A2B1)이다.
    # 모든 직선 쌍의 교점 중 정수 좌표만 모은 뒤, 그 점들을 모두 포함하는 가장 작은 사각형에 별을 찍는다.
    # 시간 복잡도: O(n^2 + 가로 * 세로) (n은 직선의 수, 가로와 세로는 결과 사각형의 크기)
    stars = set()
    for (a1, b1, c1), (a2, b2, c2) in combinations(lines, 2):
        det = a1 * b2 - a2 * b1
        if det == 0:  # 기울기가 같은 두 직선은 평행하므로 교점이 없다
            continue
        x_numerator, y_numerator = b1 * c2 - b2 * c1, a2 * c1 - a1 * c2
        # 분자가 100억 단위까지 커져 실수 나눗셈은 오차가 날 수 있으므로, 정수인지는 나머지로 판별한다
        if x_numerator % det == 0 and y_numerator % det == 0:
            stars.add((x_numerator // det, y_numerator // det))

    xs = [x for x, _ in stars]
    ys = [y for _, y in stars]
    min_x, max_x, min_y, max_y = min(xs), max(xs), min(ys), max(ys)

    board = [["."] * (max_x - min_x + 1) for _ in range(max_y - min_y + 1)]
    for x, y in stars:
        board[max_y - y][x - min_x] = "*"  # 결과의 첫 행이 맨 위(y가 가장 큰 줄)라서 y는 뒤집어 넣는다
    return ["".join(row) for row in board]
